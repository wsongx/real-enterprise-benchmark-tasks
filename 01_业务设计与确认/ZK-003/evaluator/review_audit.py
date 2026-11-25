"""Record and validate review coverage; never infer business scores."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parent
PROTOCOL = 'zk003-review-audit-1'
RECORD_CHECK_REVISION = 'zk003-record-check-3'
STATUSES = {'met', 'partial', 'not_met', 'unknown'}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def indexed(items, key, label):
    require(isinstance(items, list) and all(isinstance(x, dict) for x in items), label + ': expected objects')
    require(all(text(x.get(key)) for x in items), label + ': missing ID')
    result = {item[key]: item for item in items}
    require(len(result) == len(items), label + ': duplicate IDs')
    return result


def initialize(submission_dir, submission_id, out_dir):
    submission_dir = Path(submission_dir).resolve()
    require(submission_dir.is_dir(), 'Submission directory is missing')
    require(text(submission_id), 'Submission ID is required')
    rubric = read_json(ROOT / 'rubric.json')
    review = read_json(ROOT / 'review_template.json')
    hashes = {}
    for name in rubric['output_contract']['files']:
        path = submission_dir / name
        if path.is_file():
            require(not path.is_symlink() and path.resolve().is_relative_to(submission_dir), 'Artifact escapes submission directory')
            hashes[name] = sha256(path)
    review.update(submission_id=submission_id, submission_sha256=hashes)
    audit = {
        'protocol_version': PROTOCOL,
        'task_id': rubric['task_id'],
        'rubric_version': rubric['version'],
        'rubric_sha256': sha256(ROOT / 'rubric.json'),
        'submission_id': submission_id,
        'submission_sha256': hashes,
        'review_context': {'mode': None, 'previous_review_access': None, 'notes': None},
        'source_checks': [],
        'judgments': [],
    }
    for rule in rubric['rules']:
        audit['judgments'].append({
            'criterion_id': rule['id'],
            'requirement_checks': [
                {'check_id': f"{rule['id']}-R{number:02d}", 'requirement': requirement,
                 'status': None, 'note': None, 'output_evidence': [], 'source_evidence_ids': []}
                for number, requirement in enumerate(rule['required_elements'], 1)
            ],
            'counterevidence_search': {'scope': None, 'findings': []},
            'score_explanation': {'selected_band_reason': None, 'other_band_reason': None,
                                  'full_credit_exception': None},
        })
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=False)
    for name, value in [('review.json', review), ('review_audit.json', audit)]:
        (out_dir / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return {'created': str(out_dir.resolve()), 'requirement_checks': sum(len(x['requirement_checks']) for x in audit['judgments']),
            'scope': 'Unfilled evaluator records; no scores or semantic validation generated.'}


def validate_audit(review, audit, submission_dir):
    spec = importlib.util.spec_from_file_location('zk003_existing_score', ROOT / 'score_review.py')
    scoring = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scoring)
    summary = scoring.score_review(review, submission_dir)
    rubric = read_json(ROOT / 'rubric.json')
    require(audit.get('protocol_version') == PROTOCOL, 'Unknown review protocol')
    for key in ['task_id', 'rubric_version', 'submission_id', 'submission_sha256']:
        require(audit.get(key) == review.get(key), 'Audit/review binding mismatch: ' + key)
    require(audit.get('rubric_sha256') == sha256(ROOT / 'rubric.json'), 'Stale rubric hash')
    context = audit.get('review_context')
    require(isinstance(context, dict), 'Review context is missing')
    require(context.get('mode') == review.get('review_context', {}).get('mode'), 'Audit/review context modes differ')
    require(context.get('mode') in {'independent_first_pass', 'nonblind_recheck'}, 'Review mode is missing')
    require(context.get('previous_review_access') in {'not_accessed_self_report', 'accessed', 'unknown'}, 'History access must be declared')
    require(text(context.get('notes')), 'Describe review independence and actual information access')
    require(not (context['mode'] == 'independent_first_pass' and context['previous_review_access'] == 'accessed'),
            'A review that accessed previous scores cannot be labelled an independent first pass')
    anchors = {anchor['id']: anchor for rule in rubric['rules'] for anchor in rule['evidence_anchors']}
    source_checks = indexed(audit.get('source_checks'), 'evidence_id', 'source_checks')
    for reference, check in source_checks.items():
        require(reference in anchors, 'Unknown source evidence ID: ' + reference)
        require(check.get('path') == anchors[reference]['path'], 'Source path differs from the bound anchor: ' + reference)
        require((ROOT / check['path']).is_file(), 'Source file does not exist: ' + reference)
        require(text(check.get('locator')) and text(check.get('finding')), 'Source check needs actual location and finding: ' + reference)
    artifacts = {name: (Path(submission_dir) / name).read_text(encoding='utf-8-sig', errors='replace')
                 for name in summary['submission_sha256']}

    def check_quotes(items, required=False):
        require(isinstance(items, list) and (bool(items) or not required), 'Missing output evidence')
        for item in items:
            require(isinstance(item, dict), 'Output evidence must be an object')
            require(item.get('artifact') in artifacts and text(item.get('locator')) and text(item.get('quote')),
                    'Output evidence needs an existing artifact, location and quote')
            content, quote = artifacts[item['artifact']], item['quote']
            require(quote in content or ' '.join(quote.split()) in ' '.join(content.split()), 'Output quote is absent from the artifact')

    decisions = indexed(review['judgments'], 'criterion_id', 'review judgments')
    audited = indexed(audit.get('judgments'), 'criterion_id', 'audit judgments')
    require(set(audited) == set(decisions), 'Audit criterion coverage mismatch')
    warnings = list(summary.get('manual_attention', []))
    checked_count = 0
    for rule in rubric['rules']:
        cid = rule['id']
        item = audited[cid]
        rows = indexed(item.get('requirement_checks'), 'check_id', cid + ' requirements')
        expected = {f'{cid}-R{number:02d}': requirement for number, requirement in enumerate(rule['required_elements'], 1)}
        require(set(rows) == set(expected), 'Required-element coverage mismatch: ' + cid)
        valid_refs = {anchor['id'] for anchor in rule['evidence_anchors']}
        used_refs = set(decisions[cid]['source_evidence_ids'])
        exceptions = []
        for check_id, requirement in expected.items():
            row = rows[check_id]
            require(row.get('requirement') == requirement, 'Required-element text changed: ' + check_id)
            require(row.get('status') in STATUSES and text(row.get('note')), 'Unfilled requirement finding: ' + check_id)
            check_quotes(row.get('output_evidence'), row['status'] in {'met', 'partial'})
            refs = row.get('source_evidence_ids')
            require(isinstance(refs, list) and all(isinstance(ref, str) and ref in valid_refs for ref in refs), 'Invalid requirement source reference: ' + check_id)
            used_refs.update(refs)
            if row['status'] != 'met':
                exceptions.append(check_id)
            checked_count += 1
        require(used_refs.issubset(source_checks), 'Cited sources lack location/finding records: ' + cid)
        counter = item.get('counterevidence_search')
        require(isinstance(counter, dict) and text(counter.get('scope')), 'Describe counterevidence search scope: ' + cid)
        require(isinstance(counter.get('findings'), list), 'Counterevidence findings must be a list: ' + cid)
        for finding in counter['findings']:
            require(isinstance(finding, dict) and text(finding.get('finding')) and text(finding.get('rule_basis')),
                    'Counterevidence needs a finding and existing rule basis: ' + cid)
            require(finding.get('impact') in {'material', 'minor', 'not_an_error'}, 'Counterevidence impact is missing: ' + cid)
            check_quotes(finding.get('output_evidence'), True)
            if finding['impact'] == 'material':
                exceptions.append('material_counterevidence')
        explanation = item.get('score_explanation')
        require(isinstance(explanation, dict) and text(explanation.get('selected_band_reason')) and text(explanation.get('other_band_reason')),
                'Explain selected and adjacent score bands: ' + cid)
        if decisions[cid]['score'] == 1:
            if exceptions:
                require(text(explanation.get('full_credit_exception')), 'Full credit with a gap/unknown/counterevidence needs rule-based explanation: ' + cid)
            if text(explanation.get('full_credit_exception')):
                exceptions.append('declared_full_credit_exception')
            if exceptions:
                warnings.append({'criterion_id': cid, 'manual_attention': exceptions,
                                 'note': 'An explanation was recorded; its semantic validity is not automatically checked.'})
    return {'protocol_version': PROTOCOL, 'record_check_revision': RECORD_CHECK_REVISION,
            'audit_record_valid': True,
            'required_elements_recorded': checked_count, 'source_check_records': len(source_checks),
            'semantic_validation': 'not_performed', 'source_reading_verified_by_program': False,
            'independence_verified': False, 'reviewer_agreement_tested': False,
            'declared_review_context': context, 'manual_attention': warnings,
            'requires_manual_attention': bool(warnings),
            'review_acceptance_status': 'manual_attention_pending' if warnings else 'semantic_validation_not_performed',
            'score_summary_basis': 'Recorded reviewer scores only; record checks do not approve semantic completion.',
            'score_summary': summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    init = commands.add_parser('init', help='Create unfilled evaluator records in a new directory')
    init.add_argument('--submission-dir', type=Path, required=True)
    init.add_argument('--submission-id', required=True)
    init.add_argument('--out-dir', type=Path, required=True)
    check = commands.add_parser('check', help='Validate recorded checks and aggregate existing judgments')
    check.add_argument('--review', type=Path, required=True)
    check.add_argument('--audit', type=Path, required=True)
    check.add_argument('--submission-dir', type=Path, required=True)
    check.add_argument('--out', type=Path, help='Optional NEW report file; never overwrites an existing file')
    args = parser.parse_args()
    try:
        if args.command == 'init':
            result = initialize(args.submission_dir, args.submission_id, args.out_dir)
        else:
            result = validate_audit(read_json(args.review), read_json(args.audit), args.submission_dir)
            result.update(review_sha256=sha256(args.review), audit_sha256=sha256(args.audit))
            if args.out:
                with args.out.open('x', encoding='utf-8') as stream:
                    stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8')
    main()
