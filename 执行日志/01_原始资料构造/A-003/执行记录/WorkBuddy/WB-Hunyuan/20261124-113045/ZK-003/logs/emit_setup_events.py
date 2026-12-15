"""Append ZK-003 setup/execution index events to the shared locked run.log.

Uses tools/benchmark_runlog.py append only. Payload files are retained as evidence.
No business requirement is added; no scoring or self-review is performed here.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261124-113045')
TASK = ROOT / 'ZK-003'
LOG = ROOT / 'run.log'
PAY = TASK / 'logs' / 'payloads'
TOOL = Path(r'D:\project\benchmark\tools\benchmark_runlog.py')
PY = sys.executable
PAY.mkdir(parents=True, exist_ok=True)

config = json.loads((TASK / 'config.json').read_text(encoding='utf-8'))
manifest = json.loads((TASK / 'source_manifest.json').read_text(encoding='utf-8'))


def ref(path):
    p = Path(path)
    return {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


events = [
    ('setup', 'CONFIG_SNAPSHOT', {
        'config_ref': ref(TASK / 'config.json'),
        'run_id': '20261124-113045',
        'config_id': 'WB-Hunyuan',
        'task_id': 'ZK-003',
        'config_unchanged_from_first_task': True,
        'config_basis': config['config_id_basis'],
        'first_task_snapshots_preserved': True,
        'first_task_snapshots_note': '根config.json与source_manifest.json是ZK-001快照，未覆盖；本题自身快照位于ZK-003目录内。',
        'model': config['model'],
        'thinking_level': None,
        'thinking_level_missing_reason': config['model']['thinking_level_missing_reason'],
        'host': config['host'],
        'session': {k: config['session'][k] for k in
                    ['session_id', 'native_file', 'conversation_request_id', 'dedicated_session', 'context_reused']},
        'tools_and_permissions': config['tools_and_permissions'],
        'skills': config['skills'],
        'monitoring': {'evidence_dir': config['monitoring']['evidence_dir'],
                       'main_log': config['monitoring']['main_log'],
                       'binding_ref': config['monitoring']['binding_ref'],
                       'launch_method': config['monitoring']['launch_method']},
        'unknown_fields': config['unknown_fields'],
        'note': '配置、模型ID、思考档与Skill状态按本会话实际可观察证据记录；未知字段保留null及原因。'
    }),
    ('execution', 'INPUT_SNAPSHOT', {
        'manifest_ref': ref(TASK / 'source_manifest.json'),
        'user_instruction': {'sha256_utf8': manifest['user_instruction']['sha256_utf8'],
                             'task_id_override': 'ZK-003'},
        'entry_instruction': {'source': manifest['entry_instruction']['source'],
                              'section': manifest['entry_instruction']['section'],
                              'sha256_utf8': manifest['entry_instruction']['sha256_utf8']},
        'task_version': manifest['task_version'],
        'rubric_version': manifest['rubric_version'],
        'rubric_version_note': manifest['rubric_version_note'],
        'materials_cutoff': manifest['materials_cutoff'],
        'input_dir': manifest['input_export']['target'],
        'input_file_count': manifest['input_export']['exported_file_count'],
        'source_to_export_hash_match': manifest['input_export']['source_to_export_hash_match'],
        'evaluator_exported': manifest['input_export']['evaluator_exported'],
        'instruction_and_tool_refs': manifest['instruction_and_tool_refs'],
        'evaluator_hash_only_count': len(manifest['evaluator_hash_only']),
        'context_reused': False,
        'extra_context_note': manifest['extra_context_note'],
        'boundary_note': 'mark start（TASK_START seq 548）早于首次打开本题task.md、材料清单或业务材料；input导出与哈希核对为start前的准备操作。',
        'old_results_preserved': True
    }),
    ('execution', 'SKILL_CATALOG', {
        'visible_dirs_at_setup': config['skills']['visible_dirs_at_setup'],
        'visible_dirs_existing_at_setup': config['skills']['visible_dirs_existing_at_setup'],
        'catalog_scope': 'setup时只读列出目录是否存在，未枚举包哈希/版本/启用范围',
        'catalog_note': config['skills']['catalog_note'],
        'limitation': '目录存在不能证明当时宿主可见、进入候选或被路由命中；未读取本机插件源码或副本。'
    }),
    ('execution', 'SKILL_STATUS', {
        'selection': {'explicitly_specified': False, 'explicitly_selected': [],
                      'basis': '本条指令未点名任何技能；执行上下文不强制使用或禁用技能。'},
        'load': {'load_observed': None,
                 'load_observed_missing_reason': config['skills']['load_observed_missing_reason']},
        'skill_into_model': None,
        'skill_into_model_missing_reason': '原生记录只能显示Skill工具调用；不能由文件存在推断正文已注入模型。',
        'sections_covered': ['技能选择', '技能加载'],
        'note': '截至本索引未观察到Skill工具调用；后续若发生，由原生快照与NATIVE_EVENT索引。'
    }),
    ('execution', 'RESOURCE_STATUS', {
        'status': 'no_separate_resource_read',
        'basis': '本题可见资源均在ZK-003/input内，按task.md与materials_manifest.json定位；未额外读取规程、模板或评审说明。',
        'evaluation_resources_note': '评审执行规程、review_audit.py及rubric正文属于后续独立评审阶段，本执行会话未读取；仅核对了版本号与文件哈希。'
    }),
]

for phase, event, data in events:
    payload = PAY / (event + '.json')
    with payload.open('w', encoding='utf-8') as stream:
        stream.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    cmd = [PY, '-B', '-X', 'utf8', str(TOOL), 'append',
           '--log', str(LOG), '--data', str(payload),
           '--run-id', '20261124-113045', '--agent', 'WorkBuddy',
           '--config-id', 'WB-Hunyuan', '--phase', phase,
           '--event', event, '--task-id', 'ZK-003']
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if result.returncode != 0:
        raise SystemExit(f'{event} append failed: {result.stdout}{result.stderr}')
    item = json.loads(result.stdout.strip().splitlines()[-1])
    print(json.dumps({'event': item['event'], 'seq': item['seq'], 'phase': item['phase'],
                      'payload': str(payload)}, ensure_ascii=False))
