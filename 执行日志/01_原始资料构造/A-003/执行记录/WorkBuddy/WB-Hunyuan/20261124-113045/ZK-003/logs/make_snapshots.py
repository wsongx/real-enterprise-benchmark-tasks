"""ZK-003 continuation setup: freeze this task's own config/input snapshots.

Preparation only. Computes hashes and copies no task.md / material content into
the model context. Does not read evaluator bodies, old answers, scores, other
tasks' deliverables or maintenance reports.
"""
from pathlib import Path
import hashlib
import json

ROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261124-113045')
TASK = ROOT / 'ZK-003'
PACK = Path(r'D:\project\benchmark\tasks\real-enterprise-v0.1')
NATIVE = Path(r'C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-11-24-12-25-51\afd1191a-99e0-48b2-a143-6b6d255ccd72.jsonl')
SESSION_ID = 'afd1191a-99e0-48b2-a143-6b6d255ccd72'
REQUEST_ID = '01a20bcda0ab7a33ab82cf7025300085'

USER_INSTRUCTION = r"""读取 D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md，
按照其中“首题采集后，继续其余五题”的指令执行，本次仅测试 ZK-003，以本条指定的任务ID为准。
沿用文档指定的本轮目录和统一run.log，保留已有结果。
启用监控，在首次读取题面、材料清单或业务材料之前记录start，冻结提交时记录submit。
本会话只执行任务，不自评。
最终回复给我产物路径、监控目录和完整stop命令。"""

ENTRY_INSTRUCTION = r"""本次只执行 ZK-003。读取 D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md，按其中监控、真实边界和停止流程执行；业务要求遵守 D:\project\benchmark测试\三Agent六任务统一测试指令.md。
续测执行根为 D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261124-113045，只新建本题目录，共用该根下run.log，不覆盖ZK-001及已有结果。本题目录已有交付时停止并报告，不自行重跑。
保持首题实际配置，记录本会话模型、思考档及Skill状态；配置变化则使用新的config_id/run_id并说明。原根config.json及source_manifest.json是首题快照，不覆盖；本题分别保存自身配置与输入来源快照并用CONFIG_SNAPSHOT/INPUT_SNAPSHOT索引。
先准备input、核实本会话原生文件并启动监控；首次打开task.md、清单或业务材料之前mark start，冻结output时mark submit。只读本题input，不读旧答案、评分、其他题或维护报告，不在此会话自评。
最终给出产物绝对路径、监控目录和完整stop命令；回复结束后由我停止采集。日志未知字段如实留空，不增加业务交付要求。"""


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    p = Path(path)
    return {'path': str(p), 'sha256': sha(p), 'size_bytes': p.stat().st_size}


def text_hash(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


# --- exported input vs packaged source: hash-only verification ---
source_agent = PACK / 'ZK-003' / 'agent'
target_input = TASK / 'input'
src = {str(p.relative_to(source_agent)): sha(p) for p in source_agent.rglob('*') if p.is_file()}
tgt = {str(p.relative_to(target_input)): sha(p) for p in target_input.rglob('*') if p.is_file()}
export_match = src == tgt
input_files = [ref(p) for p in sorted(target_input.rglob('*')) if p.is_file()]

catalog_line = next(json.loads(line) for line in
                    (PACK / 'catalog.jsonl').read_text(encoding='utf-8').splitlines()
                    if line.strip() and json.loads(line).get('id') == 'ZK-003')

instruction_refs = [ref(p) for p in [
    Path(r'D:\project\benchmark测试\三Agent六任务统一测试指令.md'),
    Path(r'D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md'),
    PACK / '运行日志格式.md',
    PACK / 'prepare_task.py',
    Path(r'D:\project\benchmark\tools\workbuddy_monitor.py'),
    Path(r'D:\project\benchmark\tools\benchmark_runlog.py'),
    Path(r'D:\project\benchmark\tools\workbuddy_session_stats.py'),
]]

evaluator_hashes = [ref(p) for p in [
    PACK / 'ZK-003' / 'evaluator' / 'rubric.json',
    PACK / 'ZK-003' / 'evaluator' / 'score_review.py',
    PACK / 'ZK-003' / 'evaluator' / 'review_audit.py',
    PACK / 'ZK-003' / 'evaluator' / 'review_template.json',
    PACK / 'ZK-003' / 'evaluator' / 'reference_messages.json',
]]

evidence_dir = TASK / 'logs' / 'native-execution'
binding_path = evidence_dir / 'binding.json'

skill_dirs = [
    Path(r'C:\Users\Admin\.workbuddypro\skills'),
    Path(r'C:\Users\Admin\WorkBuddyPro\2026-11-24-12-25-51\.workbuddypro\skills'),
]

config = {
    'format': 'benchmark-run-config-1',
    'run_id': '20261124-113045',
    'agent_name': 'WorkBuddy',
    'config_id': 'WB-Hunyuan',
    'config_id_basis': (
        '原根config.json/source_manifest.json是ZK-001首题快照，不覆盖。本会话原生providerData.model与'
        'requestModelId均为hy4，宿主环境变量CODEBUDDY_CURRENT_MODEL_ID=hy4，与首题effective_model=hy4一致；'
        '未发现配置变化，故沿用同一run_id与config_id。WB-Hunyuan是配置标签，不是已核实的界面型号/档位。'
    ),
    'continuation': {
        'first_task_id': 'ZK-001',
        'first_config_snapshot': str(ROOT / 'config.json'),
        'first_config_sha256': sha(ROOT / 'config.json'),
        'first_source_manifest_sha256': sha(ROOT / 'source_manifest.json'),
        'note': '仅作为首题配置证据读取，未覆盖；本题自身快照保存在ZK-003目录内。'
    },
    'scope': {
        'task_ids': ['ZK-003'],
        'note': '续测单题。本会话只执行ZK-003执行阶段；评分与错误分析为后续独立会话。'
    },
    'host': {
        'product': 'WorkBuddyPro',
        'version': '5.11.0.1755',
        'version_sources': ['WORKBUDDY_APP_VERSION'],
        'host_kind': 'workbuddy-desktop',
        'mode': 'craft'
    },
    'session': {
        'session_id': SESSION_ID,
        'native_file': str(NATIVE),
        'session_id_sources': ['CODEBUDDY_SESSION_ID', 'CLAUDE_SESSION_ID', 'native sessionId'],
        'conversation_request_id': REQUEST_ID,
        'native_observed_session_ids': [SESSION_ID],
        'native_observed_request_ids': [REQUEST_ID],
        'native_user_requests': 1,
        'native_scope_note': '监控启动前只读核对：38条带sessionId记录均属本会话，1个conversationRequestId，1条startsNewUserRequest；为运行器声明，不是技术隔离证明。',
        'dedicated_session': True,
        'context_reused': False
    },
    'model': {
        'ui_selected_model': None,
        'ui_selected_model_missing_reason': '界面所选型号未独立读取；宿主环境变量与原生记录中的模型ID不等同界面选择。',
        'host_env_model_id': 'hy4',
        'host_env_model_id_source': 'CODEBUDDY_CURRENT_MODEL_ID',
        'requested_model_id': 'hy4',
        'requested_model_id_source': 'native providerData.requestModelId',
        'effective_model': 'hy4',
        'effective_model_source': 'native providerData.model',
        'ui_display_name': None,
        'ui_display_name_missing_reason': '原生记录与本机环境变量未暴露界面显示名称；不猜测。',
        'thinking_level': None,
        'thinking_level_missing_reason': '原生providerData无thinking/reasoningEffort字段，也未读取宿主思考档设置；历史设置不作为本会话证据。',
        'model_switch_during_task': False,
        'model_switch_note': '截至本快照仅观测到hy4；任务期间是否切换由监控原生快照复核。'
    },
    'tools_and_permissions': {
        'permission_mode': None,
        'permission_mode_missing_reason': '本会话未从宿主数据库独立读取权限设置；首题快照记为fullAccess，不作为本题已核实证据。',
        'external_systems_allowed': None,
        'external_systems_allowed_missing_reason': '未独立核验；本题不写线上系统，不联系实际人员。',
        'budget': {
            'suggested_minutes': 30,
            'suggested_tool_calls': 100,
            'host_enforced': False,
            'basis': '统一测试指令第5条建议预算，不是业务截止时间或评分项。'
        }
    },
    'skills': {
        'visible_dirs_at_setup': [str(p) for p in skill_dirs],
        'visible_dirs_existing_at_setup': [str(p) for p in skill_dirs if p.is_dir()],
        'catalog_note': '只读列出目录是否存在；不能证明当时宿主可见、路由候选或正文注入。',
        'explicitly_selected': [],
        'loaded_for_this_task': [],
        'load_observed': None,
        'load_observed_missing_reason': '截至本快照未观察到Skill工具调用；不因目录存在假定已加载。'
    },
    'monitoring': {
        'tool': str(Path(r'D:\project\benchmark\tools\workbuddy_monitor.py')),
        'evidence_dir': str(evidence_dir),
        'main_log': str(ROOT / 'run.log'),
        'phase': 'execution',
        'task_id': 'ZK-003',
        'watched_native_file': str(NATIVE),
        'binding_ref': ref(binding_path) if binding_path.is_file() else None,
        'launch_method': 'WorkBuddy托管后台任务，无可见窗口；watch在该任务前台持续运行。',
        'start_boundary_event': '主run.log中的TASK_START（record_source=external_marker）',
        'stop_belongs_to_operator': True
    },
    'unknown_fields': [
        'ui_selected_model', 'ui_display_name', 'thinking_level',
        'permission_mode', 'skill_load_into_model', 'billing_completeness'
    ]
}

manifest = {
    'format': 'benchmark-source-manifest-1',
    'run_id': '20261124-113045',
    'config_id': 'WB-Hunyuan',
    'task_id': 'ZK-003',
    'user_instruction': {
        'text': USER_INSTRUCTION,
        'sha256_utf8': text_hash(USER_INSTRUCTION),
        'note': '按本条用户消息逐字记录；任务ID以本条指定的ZK-003为准。'
    },
    'entry_instruction': {
        'source': str(Path(r'D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md')),
        'section': '首题采集后，继续其余五题',
        'text': ENTRY_INSTRUCTION,
        'sha256_utf8': text_hash(ENTRY_INSTRUCTION),
        'note': '模板原文中的ZK-002按本条用户指令替换为ZK-003；其余文字保持模板原意。'
    },
    'task_version': catalog_line['version'],
    'task_version_source': 'catalog.jsonl ZK-003 version字段；与统一测试指令第30行声明一致',
    'rubric_version': catalog_line['rubric_version'],
    'rubric_version_source': 'catalog.jsonl ZK-003 rubric_version字段；与统一测试指令第30行声明一致',
    'rubric_version_note': '执行前仅核对版本号与哈希；未读取rubric/评审说明/试跑案例等评分正文。',
    'materials_cutoff': catalog_line['source_scope']['cutoff'],
    'materials_cutoff_source': 'catalog.jsonl ZK-003 source_scope.cutoff',
    'config_snapshot': str(TASK / 'config.json'),
    'instruction_and_tool_refs': instruction_refs,
    'evaluator_hash_only': evaluator_hashes,
    'evaluator_hash_note': '只计算文件SHA-256与大小，未读取正文，未导出evaluator到本题input。',
    'input_export': {
        'tool': str(PACK / 'prepare_task.py'),
        'source': str(source_agent),
        'target': str(target_input),
        'source_to_export_hash_match': export_match,
        'source_file_count': len(src),
        'exported_file_count': len(tgt),
        'files': input_files,
        'evaluator_exported': False,
        'note': '只复制ZK-003/agent下Agent可见文件；目录分离不是强隔离。哈希核对不向模型输出文件内容。'
    },
    'old_results_preserved': True,
    'old_results_note': '沿用本轮根目录与唯一run.log；未覆盖ZK-001及已有结果；未读取旧答案、评分、其他题产物或维护报告。',
    'extra_context_note': (
        'mark start之前的准备读取限于：两份指令文档、run-log-3格式规范、工具脚本、首题config/source_manifest快照、'
        'catalog.jsonl中ZK-003版本元数据行、本会话原生JSONL的结构与身份元数据（未向模型输出正文）、'
        '以及本题input导出后的文件名与哈希。未打开本题task.md、materials_manifest.json或任何业务材料内容。'
        'catalog元数据行含title/track/limits/source_scope摘要，仅为版本核对而读取，已如实登记。'
    )
}

for name, value in [('config.json', config), ('source_manifest.json', manifest)]:
    path = TASK / name
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

print(json.dumps({
    'config': str(TASK / 'config.json'),
    'source_manifest': str(TASK / 'source_manifest.json'),
    'config_sha256': sha(TASK / 'config.json'),
    'manifest_sha256': sha(TASK / 'source_manifest.json'),
    'task_version': manifest['task_version'],
    'rubric_version': manifest['rubric_version'],
    'input_files': len(input_files),
    'source_to_export_hash_match': export_match,
    'evaluator_files_hashed': len(evaluator_hashes),
    'binding_present': binding_path.is_file(),
}, ensure_ascii=False, indent=2))
