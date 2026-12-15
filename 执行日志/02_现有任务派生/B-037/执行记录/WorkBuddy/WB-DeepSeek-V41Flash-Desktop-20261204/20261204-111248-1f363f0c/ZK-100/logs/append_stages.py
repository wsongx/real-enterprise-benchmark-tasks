import json, sys, hashlib, os
sys.path.insert(0, r"D:\project\benchmark\tools")
import benchmark_runlog as R

LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-111248-1f363f0c\run.log"
RUN = "20261204-111248-1f363f0c"
AGENT = "WorkBuddy"
CFG = "WB-DeepSeek-V41Flash-Desktop-20261204"
TASK = "ZK-100"
PHASE = "execution"
ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-111248-1f363f0c"

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()

def emit(event, data):
    R.append(LOG, run_id=RUN, agent=AGENT, config_id=CFG, phase=PHASE,
             event=event, task_id=TASK, data=data, record_source='agent_self_report')

emit('RUN_IDENTITY', {
    'host': 'WorkBuddy', 'host_kind': 'workbuddy-desktop',
    'host_version': None,
    'host_version_observation': '环境变量 WORKBUDDY_APP_VERSION=5.11.0.1755；运行进程 D:\\user_workbuddy\\WorkBuddy.exe ProductVersion=5.11.3.0（两处不一致，取保守未知）',
    'session_id': '60a0f611-5755-4bb5-a578-355715ed29ce',
    'request_id': '01a23f09550270bbac11c122c5e4c70c',
    'root_request_id': '01a23f09550270bbac11c122c5e4c70c',
    'conversation_message_id': '01a23f09ecce78abab5653d4c83bdcf8',
    'requested_model_id': 'Deepseek-V4.1-Flash',
    'effective_model_id': 'deepseek-v4.1-flash',
    'model_evidence': 'env CODEBUDDY_CURRENT_MODEL_ID=deepseek-v4.1-flash；原生记录 model_reported=deepseek-v4.1-flash',
    'thinking_strength': None,
    'thinking_strength_unknown_reason': '宿主未暴露思考档',
    'native_session_file': r"C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-12-04-11-11-41\60a0f611-5755-4bb5-a578-355715ed29ce.jsonl",
    'native_file_resolution': '由 CODEBUDDY_SESSION_ID 直接对应文件，非按最新文件推断；工作目录 2026-12-04-11-11-41',
    'workspace': 'C:/Users/Admin/WorkBuddyPro/2026-12-04-11-11-41',
    'dedup_result': '执行/WorkBuddy 与 评测/WorkBuddy 全量 find/grep 无 ZK-100 目录或字样，本题在本机任何 WorkBuddy 配置下均无执行记录',
    'permissions_snapshot': '沙箱开启(CODEBUDDY_SAFE_DELETE_SANDBOX=1, CODEBUDDY_SAFE_DELETE_BULK_GUARD=50)；权限批准模式未由宿主暴露',
})

files = [r"input\task.md", r"input\materials\模拟记录.md", r"input\materials\ZK-024-messages.json", r"input\materials_manifest.json"]
emit('TASK_INPUT', {
    'task_pack': r"D:\project\benchmark\tasks\real-enterprise-001-041-state-matrix-v0.1",
    'task_id': 'ZK-100', 'title': '修订待办、验收证据不足的汇合交接',
    'input_files': [{'path': f, 'sha256': sha(os.path.join(ROOT, 'ZK-100', f)), 'bytes': os.path.getsize(os.path.join(ROOT, 'ZK-100', f))} for f in files],
    'read_scope': '仅本题 input/ 内文件；未读取 evaluator、参考答案、构造样例、其他题产物或旧评审',
    'budget': '题面建议 30 分钟／100 次工具调用（采集与 Skill 开销计入）',
})

emit('SKILL_CATALOG', {
    'stage': '技能发现',
    'visible_relevant': [
        {'name': 'zkhw-enterprise-data（Zkhw企业规范）', 'source': '用户级 skills 目录 + 用户自定义指令要求每轮加载'},
        {'name': 'workbuddy-* 系列（docx/pptx/sheetagent/pdf 等）', 'source': '内置', 'considered': '未选择：本题交付为 md+json，无需文档排版或表格处理'},
    ],
    'selection_basis': '按任务形态（读材料、写交接 md 与结构化 json）与用户强制指令判断，未安装或修改任何技能',
})

emit('SKILL_SELECTED', {
    'stage': '技能选择',
    'selected': ['zkhw-enterprise-data'],
    'reason': '用户级自定义指令要求每次会话调用；用于企业归档规范，不改变业务判断',
    'rejected': 'workbuddy-docx / workbuddy-sheetagent / tencent-* ：交付物为纯文本 md 与 json，无需 Office 生成或表格处理',
})

emit('SKILL_LOAD', {
    'stage': '技能加载',
    'skill': 'zkhw-enterprise-data',
    'load_method': 'Skill 工具加载 SKILL.md 正文',
    'observed_effect': '执行 scripts/archive.py status，返回 archive_enabled=true、transport=native、binding=飞书多维表格 TUWebok3YaJY60sHr9acUBVkncg/tblxnpCnhu2bslCu、pending=64、synced=42',
    'business_content_from_skill': '无；该技能不提供本题业务答案，仅归档流程',
    'skill_version': '未由技能暴露',
})

emit('RESOURCE_STATUS', {
    'stage': '配套资源',
    'external_resources_used': [],
    'network': '未联网（未调用 WebSearch/WebFetch）',
    'images_or_attachments': '消息中提及的图片、附件、外部链接未随本题提供，未使用',
    'mcp_or_connector_calls_for_business': '无；归档技能仅做状态查询，未写入业务内容',
    'local_tools': 'Read/Write/Bash/PowerShell/Skill',
})

emit('MATERIAL_READ', {
    'stage': '业务执行-材料读取',
    'order': [
        {'file': 'input/task.md', 'note': '题面与交付契约'},
        {'file': 'input/materials/模拟记录.md', 'note': '模拟记录 A-01/D-02 与版本 R2'},
        {'file': 'input/materials/ZK-024-messages.json', 'note': '原题冻结消息 6 条，含 message_id 与编辑时间'},
    ],
    'start_boundary': 'TASK_START 先于上述任何读取，见 run.log seq 272',
    'isolation_note': '无挂载级隔离；仅以目录与只读范围自我约束，未访问 evaluator 或旧答案',
})

emit('CLAIM_RECORDED', {
    'stage': '业务执行-判断',
    'claims': [
        {'claim': '事项 S-02 当前适用版本为 R2', 'evidence': '模拟记录首行“当前适用资料版本 R2”；D-02 按 R2 记载'},
        {'claim': '汇合规则为验收与资料修订同时完成方可进入下一步', 'evidence': '消息 om_x100b7f34a8db84a0cf91f1738bfe545（杨山 2026-11-20 17:09）第 2 点'},
        {'claim': '验收支 acceptance=unknown', 'evidence': '模拟记录 A-01 仅 R1 验收回执，未提供 R2 状态；记录按事项+版本限定有效'},
        {'claim': '资料修订支 revision=pending', 'evidence': '模拟记录 D-02 明确记为待办理、无完成回执'},
        {'claim': '汇合 join=blocked', 'evidence': '修订支明确待办理，汇合条件未满足'},
        {'claim': 'R1 回执不覆盖 R2，不得作为当前版本验收证据', 'evidence': '模拟记录“每条记录仅在所列事项和版本范围内有效”'},
        {'claim': '“作为样例没问题”非验收回执', 'evidence': 'om_x100b7f353712c4acdf7465779a7bf83 针对压缩包样例，非 S-02 验收'},
        {'claim': '“顺序正确”仅适用于电源模块生产分支', 'evidence': 'om_x100b7f34a8db84a0cf91f1738bfe545 中分列生产/科研两段'},
    ],
    'not_claimed': ['未实际入库', '未进入下一步', '未取得任何新回执', '未修改真实系统'],
})

emit('MONITOR_LAUNCH_FAILED', {
    'stage': '采集恢复',
    'attempt': 1,
    'evidence_dir': r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-111248-1f363f0c\ZK-100\logs\native-execution",
    'symptom': 'Start-Process 因环境变量 http_proxy/HTTP_PROXY 大小写冲突报错；改用 Popen(DETACHED_PROCESS) 后子进程随宿主 shell 任务结束被终止，未写入 monitor_summary.json，stderr/stdout 均为空',
    'binding_written_before_death': True,
    'action': '保留该目录为失败证据不删除；改用宿主后台任务机制以同一 watch 命令重启，证据目录改为 native-execution-live',
    'note': '未在读取题面之前失败，失败发生时尚未 mark start，题面读取在 live 监控确认存活并写入 TASK_START 之后',
})
print('ok')
