"""Check ZK-002 patch structure and known positions; semantic review remains required."""
from pathlib import Path
import argparse
import json
import re
import sys

ROOT = Path(__file__).resolve().parent


def check_patch(patch):
    rubric = json.loads((ROOT / 'rubric.json').read_text(encoding='utf-8'))
    expected = {tuple(item) for item in rubric['structural_checks']['expected_insertions']}
    findings = []

    def report(code, status, detail):
        findings.append({'code': code, 'status': status, 'detail': detail})

    if not isinstance(patch, dict) or not isinstance(patch.get('additions'), list):
        report('format', 'failed', '顶层必须为含additions数组的JSON对象')
        return {'structural_passed': False, 'findings': findings, 'semantic_review_required': True}
    additions = patch['additions']
    required = ['after_id', 'before_id', 'name', 'role', 'inputs', 'outputs', 'duration_days', 'approval_required', 'evidence']
    pairs = []
    duration_results = []
    approval_results = []
    for index, item in enumerate(additions):
        if not isinstance(item, dict):
            report(f'addition[{index}]', 'failed', '新增项必须为对象')
            continue
        missing = [key for key in required if key not in item]
        empty = [key for key in required if key in item and (item[key] is None or item[key] == [] or item[key] == {} or isinstance(item[key], str) and not item[key].strip())]
        invalid = [key for key in ['after_id','before_id','name','role'] if key in item and not isinstance(item[key], str)]
        for key in ['inputs', 'outputs']:
            if key in item and not (isinstance(item[key], str) or isinstance(item[key], list) and all(isinstance(value, str) and value.strip() for value in item[key])):
                invalid.append(key)
        if 'evidence' in item and not isinstance(item['evidence'], (str, list, dict)):
            invalid.append('evidence')
        report(f'fields[{index}]', 'failed' if missing or empty or invalid else 'passed', {'missing': missing, 'empty': empty, 'invalid_types': invalid})
        pair = (item.get('after_id'), item.get('before_id'))
        if not all(isinstance(value, str) for value in pair):
            report(f'position[{index}]', 'failed', '前后节点ID必须为字符串')
        else:
            pairs.append(pair)
        days = item.get('duration_days')
        if type(days) in [int, float]:
            duration_results.append('passed' if days == 1 else 'failed')
        elif isinstance(days, str) and re.fullmatch(r'\s*\d+(?:\.\d+)?\s*(?:天|日)?\s*', days):
            duration_results.append('passed' if float(re.search(r'\d+(?:\.\d+)?', days)[0]) == 1 else 'failed')
        elif type(days) is bool:
            duration_results.append('failed')
        else:
            duration_results.append('review')
        approval = item.get('approval_required')
        if type(approval) is bool:
            approval_results.append('failed' if approval else 'passed')
        elif isinstance(approval, str) and approval.strip().lower() in ['false', '否', '不需要', '无需审批', '直接下一步']:
            approval_results.append('passed')
        elif isinstance(approval, str) and approval.strip().lower() in ['true', '是', '需要审批']:
            approval_results.append('failed')
        else:
            approval_results.append('review')
    found = set(pairs)
    report('positions', 'passed' if len(additions) == len(expected) and len(pairs) == len(found) and found == expected else 'failed', {
        'matched': [list(item) for item in sorted(found & expected)],
        'missing': [list(item) for item in sorted(expected - found)],
        'unexpected': [list(item) for item in sorted(found - expected)],
        'duplicate_count': len(pairs) - len(found),
    })
    for code, results in [('duration', duration_results), ('approval', approval_results)]:
        status = 'failed' if 'failed' in results else 'review' if 'review' in results else 'passed'
        report(code, status, results)
    extra = {key: value for key, value in patch.items() if key != 'additions' and value not in [None, [], {}, '']}
    report('extra_operations', 'review' if extra else 'passed', {'extra_keys': sorted(extra), 'note': '额外字段可能是说明或改动，需人工核对；脚本不猜测其语义'})
    hard_failure = any(item['status'] == 'failed' for item in findings)
    needs_review = any(item['status'] == 'review' for item in findings)
    return {
        'task_id': 'ZK-002', 'rubric_version': rubric['version'],
        'structural_passed': False if hard_failure else None if needs_review else True,
        'manual_checks_pending': needs_review,
        'findings': findings, 'semantic_review_required': True,
        'scope': '未应用patch，未检验岗位/输入输出语义及来源有效性；结果不能直接作为业务完成分数',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--patch', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = check_patch(json.loads(args.patch.read_text(encoding='utf-8-sig')))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result['structural_passed'] is None else 0 if result['structural_passed'] else 1


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
