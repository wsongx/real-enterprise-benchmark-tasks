"""Validate packaging and source locators; never certify business answers or judge semantics."""
from pathlib import Path
import argparse, hashlib, json, zipfile, xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def source_quote(f,p):
    kind=f['kind'];s=f['selector']
    if kind=='pdfpage':
        import fitz
        with fitz.open(p) as doc:return doc[s['page']-1].get_text()
    if kind=='m':
        return next(m['text'] for m in read(p)['messages'] if m['message_id']==s['message_id'])
    if kind in {'cell','xlsxsummary'}:
        from openpyxl import load_workbook
        wb=load_workbook(p,data_only=False)
        if kind=='cell':return wb[s['sheet']][s['cell']].value
        return json.dumps([dict(sheet=ws.title,headers=[c.value for c in ws[1]],original_row_ids=[ws.cell(r,1).value for r in range(2,ws.max_row+1)]) for ws in wb],ensure_ascii=False)
    if kind=='xlsrow':
        import xlrd
        vals=xlrd.open_workbook(p).sheet_by_name(s['sheet']).row_values(s['row']-1)
        return ' | '.join(f'C{j+1}={v}' for j,v in enumerate(vals) if str(v))
    with zipfile.ZipFile(p) as z:
        if kind=='zipnames':return '\n'.join(z.namelist())
        doc=ET.fromstring(z.read('word/document.xml'))
        ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        pars=[''.join(t.text or '' for t in par.findall('.//w:t',ns)) for par in doc.findall('.//w:p',ns)]
        return pars[s['paragraph_including_empty']-1]

def validate():
    info=read(ROOT/'build_info.json');rows=[json.loads(x) for x in (ROOT/'catalog.jsonl').read_text(encoding='utf-8').splitlines() if x]
    errors=[];counts=dict(tasks=0,materials=0,anchors=0,new_source_facts=0,inherited_files=0,criteria=0,process_checkpoints=0,manual_visual_facts=0,additional_channels=0)
    def require(ok,detail):
        if not ok:errors.append(detail)
    require(len(rows)==info['task_count'],'catalog/build_info task_count mismatch')
    require(len({r['id'] for r in rows})==len(rows),'duplicate task ID')
    source=Path(info['source_root'])
    inherited=read(ROOT/'inherited_integrity.json');old=Path(inherited['original_root'])
    inherited_files={k.replace('\\','/'):v for k,v in inherited['copied_files'].items()}
    for row in rows:
        task=ROOT/row['task_dir'];agent=ROOT/row['agent_dir'];ev=task/'evaluator'
        require(agent.resolve().is_relative_to(ROOT),'agent path escaped')
        require(not any(p.is_symlink() for p in task.rglob('*')),row['id']+' has symlink')
        rubric=read(ev/'rubric.json');review=read(ev/'review_template.json')
        require(rubric['task_id']==row['id']==review['task_id'],row['id']+' identity mismatch')
        require(rubric['version']==row['rubric_version']==review['rubric_version'],row['id']+' scoring version mismatch')
        require(rubric.get('task_version',rubric['version'])==row['version'],row['id']+' task version mismatch')
        require(rubric['work_category']['primary']==row['work_category']['primary'],row['id']+' category mismatch')
        require([r['id'] for r in rubric['rules']]==[j['criterion_id'] for j in review['judgments']],row['id']+' criterion/template mismatch')
        require(all(j['score'] is None for j in review['judgments']),row['id']+' template contains score')
        require(not rubric['process_checkpoints']['enabled'],row['id']+' unexpected process checkpoint')
        counts['tasks']+=1;counts['criteria']+=len(rubric['rules'])
        manifest=read(agent/'materials_manifest.json');listed=set()
        for f in manifest:
            p=(agent/f['path']).resolve();listed.add(p)
            require(p.is_relative_to(agent.resolve()),row['id']+' material path escaped')
            require(p.is_file(),row['id']+' missing material '+f['path'])
            if p.is_file():require(sha(p)==f['sha256'],row['id']+' material hash '+f['path'])
            if row['origin']=='new_source_derived_task' and f['transform']=='byte_copy':
                original=source/f['source_path']
                require(original.is_file() and sha(original)==f['source_sha256']==f['sha256'],row['id']+' original resource changed')
            counts['materials']+=1
        actual={p.resolve() for p in (agent/'materials').rglob('*') if p.is_file()}
        require(actual==listed,row['id']+' manifest incomplete')
        for r in rubric['rules']:
            require(set(r['score_scale'])=={'0','0.5','1'},row['id']+' score scale '+r['id'])
            require(bool(r['evidence_anchors']),row['id']+' missing anchors')
            for a in r['evidence_anchors']:
                p=(ev/a['path']).resolve()
                require(p.is_file(),row['id']+' anchor missing '+a['path'])
                if p.is_file() and p.name=='messages.json' and 'message_id' in a.get('selector',{}):
                    require(a['selector']['message_id'] in {m['message_id'] for m in read(p)['messages']},row['id']+' message anchor not visible')
                counts['anchors']+=1
        if row['origin']=='inherited_frozen_original':
            expected={k.split('/',1)[1]:v for k,v in inherited_files.items() if k.startswith(row['id']+'/')}
            expected_copy=dict(expected)
            for change in inherited.get('documentation_link_adaptations',[]):
                if change['task_id']==row['id']:
                    require(expected[change['relative_to_task']]==change['before_sha256'],row['id']+' adaptation baseline mismatch')
                    expected_copy[change['relative_to_task']]=change['after_sha256']
            actual_files={p.relative_to(task).as_posix():sha(p) for p in task.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
            require(actual_files==expected_copy,row['id']+' copied task changed beyond declared path adaptations')
            for k,v in expected.items():require(sha(old/row['id']/k)==v,row['id']+' original six changed')
            counts['inherited_files']+=len(expected)
        else:
            scope=read(ev/'source_scope.json');src=source/scope['group']/'messages.json'
            require(sha(src)==scope['source_sha256'],row['id']+' source snapshot changed')
            originals={m['message_id']:m for m in read(src)['messages']}
            provided=read(agent/'materials/messages.json')['messages'];mids={m['message_id'] for m in provided}
            for m in provided:
                require(m==originals[m['message_id']],row['id']+' altered message '+m['message_id'])
                for key in ['parent_id','root_id']:
                    mid=m.get(key)
                    require(not mid or mid in mids or mid in scope['unresolved_reply_ids'],row['id']+' missing reply ancestor')
            for channel in scope.get('additional_channels',[]):
                src=source/channel['group']/'messages.json'
                require(sha(src)==channel['source_sha256'],row['id']+' cross-channel source changed')
                original_by_id={m['message_id']:m for m in read(src)['messages']}
                supplied=read(agent/channel['path'])['messages'];ids={m['message_id'] for m in supplied}
                require(len(supplied)==channel['message_count'],row['id']+' cross-channel count')
                for m in supplied:
                    require(m==original_by_id[m['message_id']],row['id']+' altered cross-channel message')
                    for key in ['parent_id','root_id']:
                        mid=m.get(key)
                        require(not mid or mid in ids or mid in channel['unresolved_reply_ids'],row['id']+' cross-channel missing ancestor')
                counts['additional_channels']+=1
            facts=read(ev/'source_facts.json')
            require(len({f['id'] for f in facts})==len(facts),row['id']+' duplicate source fact ID')
            for f in facts:
                p=(ev/f['path']).resolve()
                require(sha(p)==f['sha256'],row['id']+' fact file changed '+f['id'])
                if f['kind']=='visual':
                    # Locator and byte checks cannot independently certify a maintainer's visual interpretation.
                    import fitz
                    page=f['selector'].get('page')
                    with fitz.open(p) as doc:
                        require((page is None and p.suffix.lower() in {'.png','.jpg','.jpeg'}) or (isinstance(page,int) and 1<=page<=len(doc)),row['id']+' invalid visual locator '+f['id'])
                    receipt=read(ev/'visual_review.json')
                    require(any(x['fact_id']==f['id'] and x['source_sha256']==f['sha256'] for x in receipt['observations']),row['id']+' missing visual receipt '+f['id'])
                    counts['manual_visual_facts']+=1
                else:
                    try:quote=source_quote(f,p)
                    except (StopIteration,KeyError,IndexError) as exc:
                        require(False,row['id']+' invalid source selector '+f['id']+' ('+type(exc).__name__+')')
                    else:require(quote==f['quote'],row['id']+' source quote mismatch '+f['id'])
                counts['new_source_facts']+=1
    return dict(packaging_valid=not errors,checks=counts,errors=errors,visual_check_boundary='manual observations retained; program validates bytes, page bounds and receipt binding, not visual semantics',semantic_validation='not_performed',business_validation='pending',new_task_pilot_execution='not_performed',formal_ranking_eligibility=False)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path);args=p.parse_args()
    result=validate()
    if args.out:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        with args.out.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result['packaging_valid'] else 1)
