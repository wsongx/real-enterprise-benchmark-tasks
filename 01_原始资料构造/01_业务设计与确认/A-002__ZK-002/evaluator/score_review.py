"""Aggregate a completed evidence review; does not act as an AI Judge."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parent
RECORD_CHECK_REVISION = 'zk002-structural-review-1'


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def score_review(review, submission_dir=None):
    rubric = json.loads((ROOT / 'rubric.json').read_text(encoding='utf-8'))
    if review.get('task_id') != rubric['task_id']:
        raise ValueError('任务ID不匹配')
    if review.get('rubric_version') != rubric['version']:
        raise ValueError('评分表与判据版本不一致')
    if review.get('review_status') != 'completed':
        raise ValueError('空白或未完成的评分表不能产生分数')
    if not all(_text(review.get(key)) for key in ['reviewer', 'reviewer_version', 'submission_id']):
        raise ValueError('需记录评审者、评审版本和运行ID')
    if submission_dir is None or not Path(submission_dir).is_dir():
        raise ValueError('需要被测产物目录，以核对实际文件、引用和哈希')
    submission_dir = Path(submission_dir).resolve()
    allowed_files = set(rubric['output_contract']['files'])
    artifacts = {}
    hashes = {}
    contract_errors = []
    structural_check = None
    for name in allowed_files:
        path = submission_dir / name
        if not path.is_file():
            contract_errors.append({'artifact': name, 'error': 'missing_file'})
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(submission_dir):
            raise ValueError('产物路径超出本次运行目录')
        content = path.read_bytes()
        hashes[name] = hashlib.sha256(content).hexdigest()
        try:
            artifacts[name] = content.decode('utf-8-sig')
        except UnicodeDecodeError:
            artifacts[name] = content.decode('utf-8-sig', errors='replace')
            contract_errors.append({'artifact': name, 'error': 'invalid_utf8'})
        if name.endswith('.json'):
            try:
                structured = json.loads(artifacts[name])
                array_key = 'additions' if name == 'patch.json' else 'evidence'
                if not isinstance(structured, dict) or not isinstance(structured.get(array_key), list) or not structured[array_key]:
                    raise ValueError('missing array')
                if name == 'evidence.json' and any(
                    not isinstance(item, dict) or not all(_text(item.get(key)) for key in ['claim','source','locator','kind'])
                    for item in structured[array_key]
                ):
                    raise ValueError('invalid evidence item')
                if name == 'patch.json':
                    module_spec = importlib.util.spec_from_file_location('patch_checks', ROOT / 'check_patch.py')
                    checker = importlib.util.module_from_spec(module_spec)
                    module_spec.loader.exec_module(checker)
                    structural_check = checker.check_patch(structured)
                    if structural_check['structural_passed'] is False:
                        contract_errors.append({'artifact': name, 'error': 'patch_structural_failure'})
            except ValueError:
                contract_errors.append({'artifact': name, 'error': 'invalid_json_contract'})
    if review.get('submission_sha256') != hashes:
        raise ValueError('评分表绑定的产物哈希与实际文件不一致')

    def check_output_evidence(items, required):
        if not isinstance(items, list) or (required and not items):
            raise ValueError('非零分或关键错误必须引用实际输出证据')
        for item in items:
            if not isinstance(item, dict):
                raise ValueError('输出证据需为artifact、locator、quote对象')
            name = item.get('artifact')
            if name not in artifacts or not _text(item.get('locator')) or not _text(item.get('quote')):
                raise ValueError('输出证据缺文件、位置或原文')
            quote = item['quote']
            if quote not in artifacts[name] and ' '.join(quote.split()) not in ' '.join(artifacts[name].split()):
                raise ValueError('引用原文在实际产物中不存在')

    judgments = review.get('judgments')
    if not isinstance(judgments, list) or len(judgments) != len(rubric['rules']):
        raise ValueError('判据数目不匹配')
    if not all(isinstance(item, dict) for item in judgments):
        raise ValueError('评分项格式错误')
    by_id = {item.get('criterion_id'): item for item in judgments}
    if len(by_id) != len(judgments):
        raise ValueError('存在重复判据')
    context = review.get('review_context')
    if not isinstance(context, dict) or context.get('mode') not in {'self_review', 'independent_first_pass', 'nonblind_recheck', 'unknown'} or not _text(context.get('notes')):
        raise ValueError('记录评审方式及实际信息访问限制；模型相同不等于同会话')
    if context['mode'] == 'independent_first_pass' and context.get('previous_review_access') == 'accessed':
        raise ValueError('已访问旧评分不能声明独立初评')
    manual_attention = []
    if context['mode'] in {'self_review', 'unknown'}:
        manual_attention.append({'criterion_id': None, 'manual_attention': ['review_not_independently_accepted'], 'note': context['notes']})
    # 结构脚本的 review 表示未判定，不是通过，也不是失败。
    structural_review = context.get('structural_review', [])
    if not isinstance(structural_review, list):
        raise ValueError('结构人工复核须为列表')
    needed = {item['code'] for item in (structural_check or {}).get('findings', [])
              if item.get('status') == 'review'}
    resolutions = {}
    for item in structural_review:
        if (not isinstance(item, dict) or item.get('code') not in needed
                or item['code'] in resolutions or item.get('decision') not in {'pass', 'fail'}
                or not _text(item.get('reason'))):
            raise ValueError('结构人工复核须逐项填写有效检查代码、结论及理由')
        check_output_evidence(item.get('output_evidence'), True)
        resolutions[item['code']] = item['decision']
    if structural_check is None:
        structural_review_status = 'unavailable'
    elif structural_check.get('structural_passed') is False:
        structural_review_status = 'failed'
    elif any(value == 'fail' for value in resolutions.values()):
        structural_review_status = 'failed'
        contract_errors.append({'artifact': 'patch.json', 'error': 'structural_manual_review_failed'})
    elif needed - resolutions.keys():
        structural_review_status = 'pending'
        manual_attention.append({'criterion_id': None,
                                 'manual_attention': ['structural_review_pending'],
                                 'note': '结构检查需人工核对：' + ', '.join(sorted(needed - resolutions.keys()))})
    else:
        structural_review_status = 'passed'
    for rule in rubric['rules']:
        judgment = by_id.get(rule['id'])
        if judgment is None:
            raise ValueError('缺少判据 ' + rule['id'])
        score = judgment.get('score')
        if type(score) not in [int, float] or score not in [0, .5, 1]:
            raise ValueError('分数必须为0、0.5或1')
        if not _text(judgment.get('reason')):
            raise ValueError('每项需写明对照判据的理由')
        references = judgment.get('source_evidence_ids')
        valid_refs = {item['id'] for item in rule['evidence_anchors']}
        if not isinstance(references, list) or not references or any(x not in valid_refs for x in references):
            raise ValueError('每项需引用该判据的有效来源证据ID')
        primary_refs = {item['id'] for item in rule['evidence_anchors']
                        if item['visible_to_agent'] and item['usage'] == 'primary'}
        if not primary_refs.intersection(references):
            raise ValueError('每项至少引用一条Agent可见的主要依据；隐藏后续不能单独作为评分依据')
        check_output_evidence(judgment.get('output_evidence'), score > 0)
        counter = judgment.get('counterevidence_check')
        if not isinstance(counter, dict) or counter.get('status') not in {'checked_none_found', 'found', 'limited'} or not _text(counter.get('scope')) or not _text(counter.get('impact_reason')):
            raise ValueError('每项需记录反证核查范围、结果及对分档的影响')
        findings = counter.get('findings')
        if not isinstance(findings, list) or (counter['status'] == 'found' and not findings) or (counter['status'] == 'checked_none_found' and findings):
            raise ValueError('反证状态与具体记录不一致')
        material = False
        for finding in findings:
            if not isinstance(finding, dict) or finding.get('impact') not in {'material', 'minor', 'not_an_error'} or not _text(finding.get('finding')) or not _text(finding.get('rule_basis')):
                raise ValueError('反证需记录实际问题、既有判据与影响')
            check_output_evidence(finding.get('output_evidence'), True)
            material = material or finding['impact'] == 'material'
        if counter['status'] == 'limited' or (score == 1 and material):
            manual_attention.append({'criterion_id': rule['id'], 'manual_attention': ['counterevidence_limited_or_material_at_full_credit'], 'note': counter['impact_reason']})
        exception = judgment.get('full_credit_exception')
        if exception is not None and not isinstance(exception, str):
            raise ValueError('满分例外说明须为文字或null')
        if score == 1 and _text(exception):
            manual_attention.append({'criterion_id': rule['id'],
                                     'manual_attention': ['declared_full_credit_exception'],
                                     'note': exception})
    unresolved = review.get('unresolved_issues', [])
    if not isinstance(unresolved, list):
        raise ValueError('待裁决分歧须为列表')
    for issue in unresolved:
        if not isinstance(issue, dict) or issue.get('criterion_id') not in by_id or not _text(issue.get('reason')):
            raise ValueError('待裁决分歧需引用有效判据并说明问题')
        manual_attention.append({'criterion_id': issue['criterion_id'],
                                 'manual_attention': ['unresolved_issue'],
                                 'note': issue['reason']})
    flagged = review.get('disqualifying_error')
    details = review.get('disqualifying_error_details')
    if type(flagged) is not bool or not isinstance(details, list) or flagged != bool(details):
        raise ValueError('关键错误标记与具体记录不一致')
    codes = {item['code'] for item in rubric['disqualifying_error_policy']}
    for item in details:
        if not isinstance(item, dict) or item.get('code') not in codes or not _text(item.get('reason')):
            raise ValueError('关键错误需给出有效错误代码和理由')
        check_output_evidence(item.get('output_evidence'), True)
    semantic_completion = all(by_id[x['id']]['score'] == 1 for x in rubric['rules'] if x['critical']) and not flagged
    validation = rubric['business_validation']['status']
    strict_completion = (0 if not semantic_completion or contract_errors else
                         None if structural_review_status == 'pending' else 1)
    output_contract_valid = (False if contract_errors else
                             None if structural_review_status == 'pending' else True)
    return {
        'task_id': rubric['task_id'], 'rubric_version': rubric['version'],
        'submission_id': review['submission_id'], 'submission_sha256': hashes,
        'task_version': rubric.get('task_version', rubric['version']),
        'work_category': rubric['work_category'],
        'evaluation_mode': context['mode'],
        'review_independence_verified': False,
        'criterion_scores': [{'criterion_id': r['id'], 'score': by_id[r['id']]['score'], 'critical': r['critical']} for r in rubric['rules']],
        'completion_parts': {p['id']: {'label': p['label'], 'criterion_ids': p['criterion_ids'],
                              'full_credit': all(by_id[c]['score'] == 1 for c in p['criterion_ids']),
                              'partial_credit': sum(by_id[c]['score'] for c in p['criterion_ids'])/len(p['criterion_ids'])}
                             for p in rubric['evaluation_parts']},
        'checkpoint_status': 'not_defined', 'checkpoint_scores': [],
        'strict_completion': strict_completion,
        'semantic_completion': int(semantic_completion),
        'output_contract_valid': output_contract_valid, 'output_contract_errors': contract_errors,
        'structural_check': structural_check,
        'structural_review_status': structural_review_status,
        'partial_credit': sum(item['score'] for item in judgments) / len(judgments),
        'business_validation_status': validation,
        'eligible_for_formal_results': False,
        'formal_eligibility_note': 'Record aggregation cannot independently approve semantic review or experimental comparability.',
        'record_check_revision': RECORD_CHECK_REVISION,
        'semantic_validation': 'not_performed',
        'requires_manual_attention': bool(manual_attention),
        'manual_attention': manual_attention,
        'review_acceptance_status': 'manual_attention_pending' if manual_attention else 'semantic_validation_not_performed',
        'scope': '汇总评审已完成的逐项判断；不自动验证语义或确认实际业务已执行',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--review', type=Path, required=True)
    parser.add_argument('--submission-dir', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = score_review(json.loads(args.review.read_text(encoding='utf-8')), args.submission_dir)
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
