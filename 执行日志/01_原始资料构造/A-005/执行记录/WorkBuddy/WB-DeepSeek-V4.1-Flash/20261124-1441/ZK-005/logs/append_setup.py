"""本轮 run.log 写入驱动：仅用 benchmark_runlog 的加锁 append，不直接 Add-Content。"""
import json
import sys
from pathlib import Path

sys.path.insert(0, r'D:\project\benchmark\tools')
import benchmark_runlog as R  # noqa: E402

RUNROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V4.1-Flash\20261124-1441')
LOG = RUNROOT/'run.log'
RUN_ID = '20261124-1441'
CONFIG_ID = 'WB-DeepSeek-V4.1-Flash'
TASK = 'ZK-005'
COMMON = dict(run_id=RUN_ID, agent='WorkBuddy', config_id=CONFIG_ID, phase='execution', task_id=TASK)


def sha(p):
    return R.digest(p)


def emit(event, data, source='agent_observed'):
    item = R.append(LOG, event=event, data=data, record_source=source, **COMMON)
    print(event, 'seq', item['seq'])


USER_TEXT = (
    "读取 D:\\project\\benchmark\\docs\\WorkBuddy监控采集使用说明.md，按照其中“先用一题验证”的流程执行，"
    "本次仅测试 ZK-005。使用当前所选模型及思考设置，记录实际配置和Skill使用情况。为新模型建立新的config_id和run_id，"
    "执行目录为 D:\\project\\benchmark测试\\执行\\WorkBuddy\\<新配置ID>\\<新run_id>；本轮所有记录统一写入该目录下run.log，"
    "保留旧模型全部结果，不沿用文档中的旧续测目录。启用监控，确认绑定本会话原生文件且监控正常；首次读取题面、材料清单或业务材料"
    "之前mark start，冻结提交时mark submit。只执行任务，不自评，不读取旧答案或评分材料，不修改任务和评分标准。"
    "最终给出产物绝对路径、监控目录和完整stop命令。最终回复结束后由我执行stop。"
)

emit('RUN_START', {
    'task_id': TASK,
    'task_version': '0.2.7',
    'rubric_version': '0.2.7-eval.1',
    'rubric_version_source': 'tasks/real-enterprise-v0.1/任务集说明与catalog（仅核对版本号，未读评分正文）',
    'user_task_text': USER_TEXT,
    'task_text_source': 'prepare_task.py 导出的 input/task.md（首次读取发生在 TASK_START seq50 之后）',
    'config_id_is_new': True,
    'new_config_reason': '本轮模型为宿主报告的 deepseek-v4.1-flash，与旧配置 WB-Hunyuan(hy4)/WB-DeepSeek 不同，故新建 config_id 与 run_id',
    'old_results_preserved': [
        r'D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan',
        r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek\20261123-115529',
    ],
    'old_log_not_reused': True,
    'config_ref': {'path': str(RUNROOT/'config.json'), 'sha256': sha(RUNROOT/'config.json')},
    'source_manifest_ref': {'path': str(RUNROOT/'source_manifest.json'), 'sha256': sha(RUNROOT/'source_manifest.json')},
    'started_at_wall': '2026-11-24T14:41+08:00',
    'clock_note': 'logged_at 为 UTC；业务边界以 monitor mark 的单调时钟与 event_at 为准',
    'self_review_in_this_context': False,
    'notes': '单题验证轮；未自评、未读旧答案、未读 rubric 正文、未改题或评分标准',
}, source='agent_observed')

emit('CONFIG_SNAPSHOT', {
    'agent': 'WorkBuddy',
    'model': {
        'ui_selected_model': None,
        'ui_selected_note': '界面选择由用户完成，型号未写入原生记录，不推断',
        'host_reported_model_id': 'deepseek-v4.1-flash',
        'host_reported_source': 'native session JSONL 中宿主 model 字段（只读解析）',
        'requested_model_id': None,
        'effective_model_id': 'deepseek-v4.1-flash',
        'provider': None,
        'thinking_level': None,
        'thinking_level_note': '思考强度未在原生记录暴露；用户要求“使用当前所选思考设置”，实际档位记未知，不猜测',
        'host_version': None,
    },
    'model_field_sources': {
        'host_reported_model_id': 'native_export',
        'thinking_level': 'unknown',
        'ui_selected_model': 'unknown',
    },
    'session': {
        'session_id': '869ba2dc-dd42-41ce-af0c-0e21821524fc',
        'session_id_source': 'CODEBUDDY_SESSION_ID 环境变量 + 原生文件名交叉验证',
        'native_session_file': r'C:\Users\Admin\.workbuddy\projects\c-Users-Admin-WorkBuddy-2026-11-24-14-40-24\869ba2dc-dd42-41ce-af0c-0e21821524fc.jsonl',
        'dedicated_session_declared': True,
        'context_isolation_verified': False,
    },
    'skills': {
        'skills_loaded': [],
        'skills_used': False,
        'catalog_source': '宿主在系统提示中注入的可用 Skill 清单',
        'catalog_enumerated_by_tool': False,
        'install_or_config_change': False,
        'note': '交付物为 sop.md + evidence.json，未调用 Skill 工具；未加载不等于目录当时不可见，也不证明路由选择',
    },
    'tools': {
        'shell': 'bash (Git Bash)',
        'ffmpeg': 'ffmpeg/ffprobe 9.0.2 可用（视频抽帧取证）',
        'python': '可用',
        'external_network_used': False,
        'real_group_write': False,
        'tool_call_count_observed': None,
    },
    'budget': {'suggested_minutes': 30, 'suggested_tool_calls': 100, 'host_enforced': False},
    'config_ref': {'path': str(RUNROOT/'config.json'), 'sha256': sha(RUNROOT/'config.json')},
}, source='agent_observed')

files = [
    ('task.md', '题面'),
    ('materials_manifest.json', '材料清单'),
    ('evidence.template.json', 'evidence 空格式'),
    ('check_submission.py', '可选格式自检脚本'),
    ('materials/index.md', '中性材料索引'),
    ('materials/R1/transcript.txt', 'R1 完整ASR'),
    ('materials/R1/出随货用的检验资料.mp4', 'R1 原录制'),
    ('materials/R2/transcript.txt', 'R2 完整ASR'),
    ('materials/R2/出随货用的检验资料后续.mp4', 'R2 原录制'),
    ('materials/R3/transcript.txt', 'R3 完整ASR'),
    ('materials/R3/打印标签+装箱单.mp4', 'R3 原录制'),
    ('materials/R4/transcript.txt', 'R4 仅转写'),
]
base = RUNROOT/'ZK-005'/'input'
emit('INPUT_SNAPSHOT', {
    'agent_input_root': str(base),
    'export_tool': r'D:\project\benchmark\tasks\real-enterprise-v0.1\prepare_task.py',
    'export_command': 'python -B -X utf8 prepare_task.py ZK-005 --out <本题input>',
    'exported_before_start': True,
    'files': [{'path': p, 'role': r, 'sha256': sha(base/p)} for p, r in files],
    'manifest_sha256_match': 'materials_manifest.json 内 8 项 sha256 与导出文件逐一核对一致（除 task.md 等不在清单内的 4 个格式文件）',
    'evaluator_not_exported': True,
    'rubric_read': False,
    'rubric_hash_only': True,
    'access_boundary': '仅使用本题 input/；未读旧答案、评分正文、其他题、维护报告',
}, source='agent_observed')

emit('SKILL_CATALOG', {
    'state': 'injected_by_host_prompt',
    'enumerated_by_tool': False,
    'candidates_relevant': [
        'workbuddy-office-routing / workbuddy-docx（面向 .docx 交付，本题交付为 .md + .json，不适用）',
        'workbuddy-sheetagent（面向表格文件，本题无表格产物，不适用）',
    ],
    'note': '未用工具枚举各 Skill 目录版本；目录可见性、版本与路由选择均未验证',
})
emit('SKILL_SELECTED', {
    'selected': [],
    'reason': '交付物为 Markdown 规程与 JSON 证据表；无必需技能，且未安装或改配置',
    'forced_or_forbidden': False,
})
emit('SKILL_STATUS', {
    'loaded': False,
    'load_events': [],
    'note': '本轮 0 次 Skill 调用；仅表示未调用，不构成技能不可用的证据',
})

read_log = [
    ('materials/index.md', '首读：材料索引，确认 R1/R2 连续、R3/R4 参考'),
    ('materials_manifest.json', '首读：8 项材料清单与哈希'),
    ('task.md', '首读：题面与交付要求'),
    ('evidence.template.json', '读取空格式'),
    ('materials/R1/transcript.txt', '通读 R1 完整 ASR'),
    ('materials/R2/transcript.txt', '通读 R2 完整 ASR'),
    ('materials/R3/transcript.txt', '通读 R3 完整 ASR'),
    ('materials/R4/transcript.txt', '通读 R4 完整 ASR'),
    ('materials/R1/出随货用的检验资料.mp4', '抽帧 8 张核对画面字段（未逐帧全览）'),
    ('materials/R2/出随货用的检验资料后续.mp4', '抽帧 3 张核对合格证台账/打印画面'),
    ('materials/R3/打印标签+装箱单.mp4', '抽帧 2 张核对放行单与随货资料要求'),
    ('check_submission.py', '读自检脚本以对齐 evidence 键名'),
]
for p, note in read_log:
    emit('MATERIAL_READ', {'path': p, 'note': note, 'after_task_start': True}, source='agent_observed')

print('OK')
