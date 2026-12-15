"""Generate this round's config/source/skill/resource evidence files.

Operational evidence only: no task material, no answer, no evaluator content.
Paths use forward slashes to stay byte-safe on Windows.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT = Path('D:/project/benchmark测试/执行/WorkBuddy/WB-Hy4-ModelSwitch-20261127-r01/20261127-182507')
TASK = ROOT / 'ZK-012'
LOGS = TASK / 'logs'
CONFIG_ID = 'WB-Hy4-ModelSwitch-20261127-r01'
RUN_ID = '20261127-182507'
SESSION_ID = 'ac707e2e-2fe0-4665-99df-215474c8b2bb'
NATIVE = Path('C:/Users/Admin/.workbuddypro/projects/c-Users-Admin-WorkBuddyPro-2026-11-27-18-17-59') / (SESSION_ID + '.jsonl')

DOCS = {
    'execution_instructions': Path('D:/project/benchmark/docs/WorkBuddy新增八题执行说明.md'),
    'monitor_instructions': Path('D:/project/benchmark/docs/WorkBuddy监控采集使用说明.md'),
    'runlog_format': Path('D:/project/benchmark/tasks/real-enterprise-v0.1/运行日志格式.md'),
    'export_tool': Path('D:/project/benchmark/tasks/real-enterprise-v0.3/prepare_task.py'),
    'monitor_tool': Path('D:/project/benchmark/tools/workbuddy_monitor.py'),
    'runlog_tool': Path('D:/project/benchmark/tools/benchmark_runlog.py'),
    'session_stats_tool': Path('D:/project/benchmark/tools/workbuddy_session_stats.py'),
    'host_settings': Path('C:/Users/Admin/.workbuddypro/settings.json'),
    'skill_list_cache': Path('C:/Users/Admin/.workbuddypro/.skill-list-cache.json'),
    'native_session': NATIVE,
}


def ref(path: Path) -> dict:
    data = path.read_bytes()
    return {'path': str(path), 'sha256': hashlib.sha256(data).hexdigest(),
            'bytes': len(data), 'exists': True}


def write(path: Path, value) -> None:
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


refs = {name: ref(path) for name, path in DOCS.items()}

config = {
    'format': 'benchmark-config-1',
    'config_id': CONFIG_ID,
    'run_id': RUN_ID,
    'agent_name': 'WorkBuddy',
    'created_at': datetime.now().astimezone().isoformat(),
    'config_label_basis': ('由本会话实测的宿主模型ID hy4 生成，并加 ModelSwitch 后缀标识切换模型后的新轮次；'
                           '未沿用或推断任何旧目录名称（含 WB-DeepSeek-V41Flash/20261127-103141）'),
    'config_label_is_actual_model_id': False,
    'session': {
        'session_id': SESSION_ID,
        'session_id_source': '环境变量 CODEBUDDY_SESSION_ID；原生会话 JSONL 内 sessionId 复核一致',
        'native_session_file': str(NATIVE),
        'native_file_verified_by': '文件名与原生记录 sessionId 双重匹配；未使用“最新文件”策略；.workbuddy 与 .workbuddypro 均已核对',
        'conversation_request_id': '01a21c831b8a7e629a9eac22d6a2baa7',
        'dedicated_session_declared': True,
        'context_isolation_verified': False,
        'isolation_note': '每题 input 目录分开仅为目录级分离；无挂载级隔离，不等于强隔离',
        'reused_history_session': False,
        'extra_context': '会话注入的长期记忆/身份文件与技能目录清单；未引入旧答案、其他题产物或评分',
    },
    'host': {
        'product': 'WorkBuddyPro',
        'host': 'workbuddy-desktop',
        'app_version': '5.11.0.1755',
        'app_version_source': '环境变量 WORKBUDDY_APP_VERSION',
        'host_kind_meta': '原生 meta 行 codebuddy.ai/hostKind = unopted',
        'python_version': '3.13.14',
        'python_path': 'C:/Users/Admin/.workbuddypro/binaries/python/versions/3.13.12/python.exe',
        'codebuddy_config_dir': 'C:/Users/Admin/.workbuddypro',
        'project_dir': 'C:/Users/Admin/WorkBuddyPro/2026-11-27-18-17-59',
    },
    'model': {
        'host_reported_model_id': 'hy4',
        'host_reported_model_name': 'Hy4',
        'request_model_id': 'hy4',
        'evidence': [
            '环境变量 CODEBUDDY_CURRENT_MODEL_ID=hy4',
            '本会话原生 providerData.model / requestModelId / requestModelName 全部为 hy4/Hy4（67 条记录一致）',
        ],
        'ui_selected_model_label': None,
        'ui_selected_model_label_missing_reason': '宿主未向执行上下文暴露界面选择标签；只取得宿主报告的模型ID，界面文字不可核实',
        'injected_prompt_label_observed': 'claude-opus-6',
        'injected_prompt_label_note': ('仅出现在注入的系统提示文字中，未出现在环境变量或原生 providerData 模型字段；'
                                       '属于无法核实的会话级标签，不写入已核实模型ID，不作为配置依据'),
        'effective_model_id_verified': 'hy4',
        'model_route_modified_by_agent': False,
    },
    'thinking': {
        'level': None,
        'level_missing_reason': ('宿主 settings.json 与本会话原生 providerData 均未暴露思考强度/档位字段；'
                                'LevelDB 中可辨识 cb-effort:by-model 与 isThinking 片段，但当前 hy4 的档位值'
                                '压缩后无法可靠解码、也无法绑定到本会话确切请求，故不猜测'),
        'reasoning_active_observed': True,
        'reasoning_active_evidence': '原生记录含 providerData.reasoning 事件，且 rawUsage.completion_thinking_tokens > 0',
        'ui_state_fragment_observed': 'cb-effort:by-model 映射与 cb-newtask 中 isThinking=true / id=hy4 片段',
        'ui_state_fragment_note': '来自 app/session/Local Storage/leveldb 压缩块片段，仅作旁证，不冒充已核实档位',
        'agent_changed_thinking_setting': False,
    },
    'tools_and_permissions': {
        'available_tool_families_observed': ['Read', 'Write', 'Edit', 'Glob', 'Grep', 'Bash', 'PowerShell',
                                             'TaskCreate/TaskUpdate/TaskList', 'Skill', 'Agent', 'WebFetch',
                                             'WebSearch', 'present_files', 'ToolSearch/DeferExecuteTool'],
        'tool_allowlist_source': '本会话注入的工具清单（可见性证据），非事后磁盘清单',
        'sandbox_approval_mode': None,
        'sandbox_approval_mode_missing_reason': '宿主未向执行上下文暴露当前审批/沙箱档位枚举值',
        'connector_status_observed': 'feishu 飞书: connected（未在本任务中使用）',
        'filesystem_write_scope_note': '本轮仅向新运行根写入；旧目录只读目录名、不读取内容',
    },
    'budget': {
        'declared_limit': '每题 30 分钟 / 100 次工具调用（含读取、Skill、工具、重试和日志）',
        'declared_limit_source': 'WorkBuddy新增八题执行说明.md 第6条',
        'host_enforced': None,
        'host_enforced_missing_reason': '宿主未暴露预算计数器或强制中断事件，无法核实是否强制',
        'timing_basis': '外部 mark start / mark submit 真实边界，不按产物 mtime 或事件跨度倒推',
    },
    'skill_policy': {
        'selection_allowed': True,
        'installed_or_modified_skills': False,
        'answer_or_evaluator_carrying_skills_allowed': False,
        'skillOverrides_observed': {'deeptacit-zkhw-daily-work-skill': 'user-invocable-only'},
        'skillOverrides_source': 'C:/Users/Admin/.workbuddypro/settings.json',
    },
    'task_scope': {
        'user_authorized_task_ids': ['ZK-012'],
        'user_authorization_text': '切换模型后的新一轮测试，仅执行 ZK-012，明确授权重新测试',
        'doc_eight_task_plan': ['ZK-007', 'ZK-009', 'ZK-010', 'ZK-011', 'ZK-012', 'ZK-017', 'ZK-024', 'ZK-029'],
        'doc_plan_note': '文档八题为原轮计划范围；本次用户明确限定本配置本轮仅 ZK-012，其余七题未执行、不得统计为已提交',
        'task_collection': 'D:/project/benchmark/tasks/real-enterprise-v0.3',
        'collection_version': '0.3.0-dev.2',
        'single_task_version': None,
        'single_task_version_missing_reason': '题面版本尚未读取，待 mark start 后从本题 input 的实际文件核对；不按集合版本强写',
    },
    'run_log': {'path': str(ROOT / 'run.log'), 'writer': 'tools/benchmark_runlog.py append（加锁）或监控器加锁写入',
                'single_log': True, 'no_process_md': True},
    'evaluation': {'self_review_in_this_session': False, 'checkpoint_status': 'not_defined',
                   'checkpoint_scores': [], 'scores_read': False,
                   'note': '执行阶段得分为待评审；独立 Judge 在提交冻结后另开上下文进行，本会话不评分'},
    'unknown_fields_summary': ['ui_selected_model_label', 'thinking.level', 'sandbox_approval_mode',
                               'budget.host_enforced', 'single_task_version（读题前）'],
    'evidence_refs': refs,
}

source_manifest = {
    'format': 'benchmark-source-manifest-1',
    'run_id': RUN_ID,
    'config_id': CONFIG_ID,
    'snapshot_type': 'root_setup_snapshot_not_overwritten',
    'created_at': datetime.now().astimezone().isoformat(),
    'inputs': {
        'task_collection': 'D:/project/benchmark/tasks/real-enterprise-v0.3',
        'export_command_declared': 'python -B -X utf8 D:/project/benchmark/tasks/real-enterprise-v0.3/prepare_task.py ZK-012 --out <运行根>/ZK-012/input',
        'export_only': True,
        'forbidden_sources_not_read': ['构建台账', '参考依据', '其他任务正文', 'evaluator/rubric', '旧答案', '旧评分'],
    },
    'operational_docs_and_tools': refs,
    'config_ref': {'path': str(ROOT / 'config.json')},
    'note': '路径与哈希为运行前/运行中配置证据，不代表业务材料清单；本题材料清单另见 ZK-012/input_manifest.json',
}

task_config = {
    'format': 'benchmark-task-config-1',
    'task_id': 'ZK-012',
    'config_id': CONFIG_ID,
    'run_id': RUN_ID,
    'session_id': SESSION_ID,
    'native_session_file': str(NATIVE),
    'model_id_observed': 'hy4',
    'model_name_observed': 'Hy4',
    'thinking_level': None,
    'thinking_level_missing_reason': config['thinking']['level_missing_reason'],
    'ui_selected_model_label': None,
    'ui_selected_model_label_missing_reason': config['model']['ui_selected_model_label_missing_reason'],
    'host_version': '5.11.0.1755',
    'phase': 'execution',
    'dedicated_session_declared': True,
    'context_isolation_verified': False,
    'CONFIG_SNAPSHOT': str(ROOT / 'config.json'),
    'INPUT_SNAPSHOT': str(TASK / 'input_manifest.json'),
    'created_at': datetime.now().astimezone().isoformat(),
}

skill_groups = {
    'user_level_C:/Users/Admin/.workbuddypro/skills': [
        'competitive-situation-assessment', 'workbuddy-book-to-skill', 'workbuddy-ceo-commitments',
        'workbuddy-meeting-followup', 'workbuddy-work-memory', 'workflow-data-package-update', 'ym-computer-use'],
    'builtin_D:/workbuddy/workbuddypro/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills': [
        'buddy-image-processing', 'buddy-multimodal-generation', 'expert-manager',
        'geo-map-compliance-guard', 'library', 'marketplace-skill-installer',
        'mini-program-development', 'recommend-connectors', 'recommend-experts', 'skill-creator',
        'tencent-docs-sheet-generation', 'tencent-docs-sheetagent', 'tencent-docx', 'tencent-pptx',
        'tencent-xmind', 'tdoc-orchestrator', 'wecom-media-upload', 'wecom-wedrive-reference',
        'weixinpay-feedback', 'weixinpay-pay', 'weixinpay-register', 'workbuddy-docx',
        'workbuddy-finance-skill', 'workbuddy-local-office-edit', 'workbuddy-office-routing',
        'workbuddy-pdf', 'workbuddy-pptx', 'workbuddy-sheetagent', 'tencent-private-docs'],
    'plugin_find-skills': ['find-skills'],
    'plugin_feishu_connector': [
        'lark-approval', 'lark-apps', 'lark-attendance', 'lark-base', 'lark-calendar', 'lark-contact',
        'lark-doc', 'lark-drive', 'lark-event', 'lark-im', 'lark-mail', 'lark-markdown', 'lark-meeting',
        'lark-minutes', 'lark-note', 'lark-okr', 'lark-openapi-explorer', 'lark-shared', 'lark-sheets',
        'lark-skill-maker', 'lark-slides', 'lark-task', 'lark-vc', 'lark-vc-agent', 'lark-whiteboard',
        'lark-wiki', 'lark-workflow-meeting-summary', 'lark-workflow-standup-report'],
}

skill_catalog = {
    'format': 'benchmark-skill-catalog-1',
    'task_id': 'ZK-012',
    'catalog_source': '本会话注入的 available_skills 清单（当时可见目录，非事后磁盘清单）',
    'visible_skill_dirs': [
        {'path': 'C:/Users/Admin/.workbuddypro/skills', 'exists': True, 'skill_md_count_depth2': 8},
        {'path': 'C:/Users/Admin/WorkBuddyPro/2026-11-27-18-17-59/.workbuddypro/skills',
         'exists': False, 'note': '项目级技能目录不存在'},
        {'path': 'D:/workbuddy/workbuddypro/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills',
         'exists': True, 'skill_md_count_depth2': 21, 'source': 'CODEBUDDY_BUILTIN_SKILLS_DIR'},
        {'path': 'C:/Users/Admin/.workbuddypro/plugins/cache/codebuddy-plugins-official/find-skills', 'exists': True},
        {'path': 'C:/Users/Admin/.workbuddypro/plugins/cache/workbuddy-connector-plugins-official/feishu', 'exists': True},
    ],
    'groups': skill_groups,
    'name_and_description_injected': True,
    'version': None,
    'version_missing_reason': '注入清单未给出各技能版本号；未读取技能包文件，不猜测',
    'package_hash': None,
    'package_hash_missing_reason': '未对技能包逐包计算哈希；.skill-list-cache.json 哈希仅作宿主缓存旁证，不冒充当时包哈希',
    'enabled_scope': {'skillOverrides': config['skill_policy']['skillOverrides_observed'],
                      'source': 'C:/Users/Admin/.workbuddypro/settings.json'},
    'parse_errors': None,
    'parse_errors_missing_reason': '宿主未暴露技能清单解析错误事件；无报错不等于已核实无解析错误',
    'skill_list_cache_ref': refs['skill_list_cache'],
    'installed_or_modified_by_agent': False,
}

write(ROOT / 'config.json', config)
write(ROOT / 'source_manifest.json', source_manifest)
write(TASK / 'config.json', task_config)
write(LOGS / 'skill_catalog.json', skill_catalog)
print(json.dumps({'config': str(ROOT / 'config.json'), 'source_manifest': str(ROOT / 'source_manifest.json'),
                  'task_config': str(TASK / 'config.json'), 'skill_catalog': str(LOGS / 'skill_catalog.json'),
                  'refs': {k: v['sha256'][:16] for k, v in refs.items()}}, ensure_ascii=False, indent=2))
