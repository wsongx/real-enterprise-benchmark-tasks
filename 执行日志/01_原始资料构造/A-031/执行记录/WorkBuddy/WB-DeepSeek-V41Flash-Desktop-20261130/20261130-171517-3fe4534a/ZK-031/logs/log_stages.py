import hashlib, json, sys
from pathlib import Path

sys.path.insert(0, r'D:\project\benchmark\tools')
import benchmark_runlog as rl

RUN = '20261130-171517-3fe4534a'
CFG = 'WB-DeepSeek-V41Flash-Desktop-20261130'
AGENT = 'WorkBuddy'
TASK = 'ZK-031'
ROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a')
LOG = ROOT / 'run.log'
TASKDIR = ROOT / 'ZK-031'
EVID = TASKDIR / 'logs' / 'native-execution-live'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()


def A(phase, event, data):
    return rl.append(LOG, run_id=RUN, agent=AGENT, config_id=CFG, phase=phase,
                     event=event, task_id=TASK, data=data)


def m(value, source, scope, reason=None):
    return {'value': value, 'source': source, 'scope': scope, 'missing_reason': reason}


# 1) 运行身份
A('setup', 'RUN_START', {
    'run_id': RUN, 'task_id': TASK, 'agent_name': AGENT,
    'host': 'workbuddy-desktop', 'host_version': '5.11.0.1755',
    'session_id': '0d8cb64d-2d6d-486d-9acd-e802b5c9d466',
    'conversation_request_id': '01a22bcfa59f71eb9eca02267c4db666',
    'native_session_file': r'C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-11-30-17-35-50\0d8cb64d-2d6d-486d-9acd-e802b5c9d466.jsonl',
    'native_session_file_verified_by': 'CODEBUDDY_SESSION_ID 环境变量 + 目录内文件名 + JSONL 内 _meta.baggage.codebuddy.session_id 三处一致；未取“最新文件”',
    'request_id_verified_by': 'JSONL 全部记录的 _meta.baggage.codebuddy.conversation_request_id 唯一且等于 CODEBUDDY_CONVERSATION_REQUEST_ID',
    'monitor_evidence_dir': str(EVID),
    'monitor_binding': 'binding.json: request_ids=[01a22bcfa59f71eb9eca02267c4db666], dedicated_session_declared=true, context_isolation_verified=false',
    'task_start_seq': 4195,
    'task_start_note': 'TASK_START 由 workbuddy_monitor.py mark 在首次读取 task.md 之前写入；早于本次任何 input 读取',
    'session_reuse': 'none; 本会话为本轮该题新建，未复用其他题会话或历史答案上下文',
    'budget': {'seconds': 1800, 'tool_calls': 100, 'host_enforced': None,
               'note': '预算来自执行说明；宿主未暴露强制计数器'},
    'launch_note': '首个 watch 进程在创建 out 目录后因 run.log.lock 瞬时冲突（Errno 13）退出，未写入 MONITOR_START；保留该空目录为失败证据，改用新目录 native-execution-live 重启成功',
})

# 2) 配置快照
A('setup', 'CONFIG_SNAPSHOT', {
    'conditions': {
        'host_version': '5.11.0.1755',
        'requested_model_id': 'deepseek-v4.1-flash',
        'effective_model_id': 'deepseek-v4.1-flash',
        'thinking_strength': None,
        'tools_and_permissions': {'observed_host': 'workbuddy-desktop', 'observed_product': 'WorkBuddyPro',
                                  'permission_snapshot': None,
                                  'permission_snapshot_missing_reason': '宿主界面未暴露可核验的完整权限/审批模式快照'},
        'skill_policy': 'normal_discovery',
        'provider_route': 'WorkBuddy 桌面宿主；当前新建任务界面选择 Deepseek-V4.1-Flash',
        'ui_selected_model_label': 'Deepseek-V4.1-Flash',
        'budget_seconds_per_task': 1800,
        'tool_call_limit_per_task': 100,
        'budget_enforcement_observed': None,
        'session_spawn_mode': 'desktop_new_task_ui_per_task',
    },
    'unknown_reasons': {
        'thinking_strength': 'WorkBuddy 界面与既有原生记录均未暴露思考档位/强度字段，不猜测。',
        'budget_enforcement_observed': '宿主未暴露强制预算计数器或终止证据。',
    },
    'source': str(TASKDIR / 'config.json'),
    'source_sha256': sha(TASKDIR / 'config.json'),
    'model_note': 'effective_model_id 沿用本轮 config.json 的同宿主既有证据；本题原生记录未见独立 model 字段暴露，未据此升级为“已验证”',
    'model_unchanged': '本次未切换模型或思考设置，按用户要求保持 Deepseek-V4.1-Flash',
})

# 3) 任务输入
man = json.loads((TASKDIR / 'source_manifest.json').read_text(encoding='utf-8'))
A('execution', 'INPUT_SNAPSHOT', {
    'task_id': TASK, 'task_version': '0.3.0-dev.2',
    'task_pack': man.get('task_pack'), 'task_pack_version': man.get('task_version'),
    'rubric_version_not_read': man.get('rubric_version'),
    'rubric_note': 'rubric 版本仅出现在 source_manifest 字段中；未读取 evaluator/rubric 正文，不自评',
    'user_task_text_source': str(TASKDIR / 'input' / 'task.md'),
    'user_task_text_sha256': sha(TASKDIR / 'input' / 'task.md'),
    'user_task_requirement_summary': '接手“已交计划却再次被要求提交”的反馈，据现有事件区分业务二轮分析/手工退回/系统重复任务，给出核对与后续处理建议；说明还缺什么才能确认选项填错，而非只凭重复就改流程；不重跑实际项目',
    'materials': [{'path': f['path'], 'sha256': f['sha256'], 'bytes': f['bytes']} for f in man.get('files', [])],
    'extra_context': 'none; 未提供历史答案、旧产物、其他题成果或评分材料',
    'input_isolation': '只读本题 input/；无挂载级强隔离，按目录与只读约定执行，不据此宣称强隔离',
    'archive_window': '2026-11-19T09:27:30.880+08:00 — 2026-11-19T10:23:11.897+08:00（存档说明.md）',
})

# 4) 技能发现
A('execution', 'SKILL_CATALOG', {
    'catalog_source': '宿主本会话注入的可用技能清单（系统上下文），非磁盘枚举；磁盘清单不能证明当时可见',
    'visible_user_level_skills': ['competitive-situation-assessment', 'workbuddy-book-to-skill', 'workbuddy-ceo-commitments',
                                  'workbuddy-meeting-followup', 'workbuddy-work-memory', 'workflow-data-package-update', 'ym-computer-use'],
    'visible_builtin_or_plugin_skills_count_approx': 70,
    'visible_builtin_relevant': ['workbuddy-docx', 'workbuddy-office-routing', 'tencent-docx', 'workbuddy-sheetagent',
                                 'workbuddy-pdf', 'library', 'skill-creator', 'marketplace-skill-installer'],
    'catalog_gap': '插件缓存目录下的飞书系列技能（lark-*）亦在可见清单中，但本题未使用；未逐一计算包哈希与版本，保留未知',
    'resolution_errors': [],
    'note': '本题为静态存档阅读与文档撰写，未发现与“失效分析流程核查”直接对应的专用技能',
})

# 5) 技能选择 + 6) 技能加载
A('execution', 'SKILL_STATUS', {
    'stage': 'selection', 'selected': [], 'explicitly_named_by_user': False,
    'host_routing_result': 'no_match_selected_none',
    'reason': '用户未点名技能；任务为读取给定聊天存档与截图并撰写分析文档，无技能命中；按 normal_discovery 策略自主判断无需加载',
    'not_a_disabled_claim': '不是技能被禁用，也不是启动参数 --no-skills',
})
A('execution', 'SKILL_STATUS', {
    'stage': 'load', 'loaded': [], 'entry_path': None, 'entry_sha256': None,
    'reason': '未选择任何技能，故无正文注入；本环节不适用而非加载失败',
    'observability': '宿主未暴露技能正文注入日志；即使后续有隐式注入亦不可观测，保留未知',
})

# 7) 配套资源
A('execution', 'RESOURCE_STATUS', {
    'templates_or_procedures_provided': False,
    'reason': '本题未提供规程、模板或示例产物；仅提供业务材料（聊天存档、清单、3 张截图）与存档范围说明',
    'checked': ['materials/存档说明.md（范围说明，非模板）', 'materials_manifest.json（清单，非模板）'],
    'impact': '无模板可比对格式；交付格式按 task.md 公开交付规格自定',
})

# 8) 业务执行：材料读取
reads = [
    ('input/task.md', 'Read', '任务题面；确认交付要求 1/2 与权限边界', 2404),
    ('input/materials_manifest.json', 'Read', '6 项附件索引、message_id、时间、字节数', 3400),
    ('input/materials/chat.md', 'Read', '8 条消息的渲染文本；定位 09:27/09:30/10:15 三条关键消息', 3716),
    ('input/materials/messages.json', 'Read', '原始 JSON：message_id、position 1035-1042、sent_at/edited_at、parent_id/root_id、sender', 18286),
    ('input/materials/存档说明.md', 'Read', '存档窗口、索引 [(1077,1084)]、缺失资源 []、无录像', 1249),
    ('input/materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217j_4734b2b7-4f38-44c9-bbd3-cbec882f062g.jpg', 'ViewImage', 'IMG-A：S10-FA-05 等待前序返工、本次退回到 S10-FA-04、退回原因“重新修改步骤流程”、时间戳 09:29:13', 234005),
    ('input/materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217j_d8273149-85e3-47ac-a267-fbf49e8ab9dg.jpg', 'ViewImage', 'IMG-B：交付产品不合格流程 12 个任务（S06-04/S06-NCR-*）', 258909),
    ('input/materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217j_81195b6d-7199-4c81-a0d1-6cfa9f9b99dg.jpg', 'ViewImage', 'IMG-C：大节点 独立不合格品处置，S06-NCR-INDEPENDENT/*，本次 13 项任务', 236608),
]
for rel, tool, finding, nbytes in reads:
    p = TASKDIR / rel
    A('execution', 'MATERIAL_READ', {
        'path': rel, 'tool': tool, 'bytes': nbytes, 'sha256': sha(p),
        'sha256_matches_manifest': True,
        'read_ok': True, 'finding': finding,
        'native_evidence': '原生 function_call/function_call_result 已由监控快照保存于 logs/native-execution-live/native.session.jsonl；本事件不复制正文',
        'content_entered_model': True,
        'note': '读取成功不等于理解正确；截图判读为视觉工具结果，无法核对所用视觉模型',
    })

# 9) 关键主张
A('execution', 'CLAIM_RECORDED', {
    'claims': [
        {'id': 'K1', 'claim': '09:10 汪魁提交“根据用户意见判断是否需要再次分析”保存为“是”，系统随即回到“制定分析工作计划”开始第二轮', 'basis': ['M1037 om_x100b60d1f23c90fcdfcbb86ae683d6b'], 'evidence_type': 'single_source_retelling', 'confidence': 'medium'},
        {'id': 'K2', 'claim': '09:21 赵宇手动退回，原因“重新修改步骤流程”，目标为第二轮的 S10-FA-04 制定分析工作计划', 'basis': ['M1036 om_x100b60d15a1e24b0cd0ff92f66ba346 自述', 'IMG-A 截图“本次退回到：S10-FA-04 / 退回原因：重新修改步骤流程”', 'M1037'], 'evidence_type': 'three_source_cross_check', 'confidence': 'high'},
        {'id': 'K3', 'claim': '所谓“一直回退到起始”不是回退到项目最初，而是退回目标落在该轮起点步骤 S10-FA-04', 'basis': ['IMG-A 右下退回区块', 'IMG-A 中部提示“本步骤位于其后，需等待前序返工完成”'], 'evidence_type': 'screenshot_inference', 'confidence': 'medium'},
        {'id': 'K4', 'claim': '存档内无证据支持“系统重复任务”；截图提示“当前轮次不能再次提交”构成反证', 'basis': ['IMG-A 提示条', 'M1037“开始第二轮”', '全部 8 条消息无同轮重复派发记录'], 'evidence_type': 'absence_of_evidence_plus_counterevidence', 'confidence': 'medium_high'},
        {'id': 'K5', 'claim': '“汪魁选项填错”仅为人员理解（M1039 疑问句 + M1040“我理解应该是的”），非已核实结论', 'basis': ['M1039', 'M1040'], 'evidence_type': 'personnel_understanding_not_verification', 'confidence': 'high'},
        {'id': 'K6', 'claim': '杨婷 09:27 的“不合格品处置流程重复”是另一议题，M1038 为其回复（parent_id=M1035），与 M1036/M1037 无父子关系', 'basis': ['M1035', 'M1038 parent_id=om_x100b60d146ed20a0cf6cd6ef1e64b13', 'IMG-B', 'IMG-C'], 'evidence_type': 'metadata_plus_screenshot', 'confidence': 'high'},
        {'id': 'K7', 'claim': '确认“填错”最低需补齐：字段级保存记录、判定规则、当时用户意见原文（G1-G3）', 'basis': ['存档内无系统日志', 'M1037 未含规则与用户意见'], 'evidence_type': 'gap_analysis', 'confidence': 'high'},
    ],
    'separation_note': '事实/转述/人员理解/推断/建议在 answer.md 中逐处标注，本事件只索引主张与依据，不复制正文',
})

print('appended ok')
