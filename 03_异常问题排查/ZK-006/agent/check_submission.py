"""Optional public format check. Does not assess business correctness."""
from pathlib import Path
import argparse
import json
import re
import sys

MAIN_ARTIFACT = 'assessment.md'


def check_submission(output_dir):
    directory = Path(output_dir).resolve()
    artifacts = {}
    errors = []
    for name in [MAIN_ARTIFACT, 'evidence.json']:
        path = directory / name
        if not path.is_file():
            errors.append({'artifact': name, 'error': 'missing_file'})
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(directory):
            errors.append({'artifact': name, 'error': 'outside_output_directory'})
            continue
        try:
            artifacts[name] = path.read_text(encoding='utf-8-sig')
        except UnicodeDecodeError:
            errors.append({'artifact': name, 'error': 'invalid_utf8'})
    if 'evidence.json' in artifacts:
        try:
            value = json.loads(artifacts['evidence.json'])
        except ValueError:
            errors.append({'artifact': 'evidence.json', 'error': 'invalid_json'})
        else:
            if not isinstance(value, dict) or not isinstance(value.get('evidence'), list) or not value['evidence']:
                errors.append({'artifact': 'evidence.json', 'error': 'expected_object_with_nonempty_evidence_array'})
            else:
                for index, item in enumerate(value['evidence']):
                    if not isinstance(item, dict) or not all(
                        isinstance(item.get(key), str) and item[key].strip()
                        for key in ['ref_id', 'claim', 'source', 'locator', 'kind']
                    ):
                        errors.append({'artifact': 'evidence.json', 'item_index': index, 'error': 'missing_or_empty_evidence_field'})
                        continue
                    target = artifacts.get(MAIN_ARTIFACT)
                    if target is not None and not re.search(r'(?<![\w.-])' + re.escape(item['ref_id']) + r'(?![\w.-])', target):
                        errors.append({'artifact': 'evidence.json', 'item_index': index,
                                       'error': 'unresolved_evidence_ref_id', 'ref_id': item['ref_id']})
    return {'passed': not errors, 'errors': errors,
            'scope': '文件、UTF-8、证据JSON对象/必填键及正文标识存在性；不验证事实、来源支持、关键规则覆盖或业务完成'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    result = check_submission(args.output_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    raise SystemExit(main())
