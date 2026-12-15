"""提交与收尾事件写入 run.log（加锁 append）。"""
import sys
from pathlib import Path

sys.path.insert(0, r'D:\project\benchmark\tools')
import benchmark_runlog as R  # noqa: E402

RUNROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V4.1-Flash\20261124-1441')
LOG = RUNROOT/'run.log'
TASK = 'ZK-005'
OUT = RUNROOT/TASK/'output'
COMMON = dict(run_id='20261124-1441', agent='WorkBuddy', config_id='WB-DeepSeek-V4.1-Flash',
              phase='execution', task_id=TASK)


def sha(p):
    return R.digest(p)


def emit(event, data, source='agent_observed'):
    item = R.append(LOG, event=event, data=data, record_source=source, **COMMON)
    print(event, 'seq', item['seq'])


emit('OUTPUT_SUBMITTED', {
    'output_dir': str(OUT),
    'artifacts': [
        {'path': 'sop.md', 'sha256': sha(OUT/'sop.md'), 'bytes': (OUT/'sop.md').stat().st_size},
        {'path': 'evidence.json', 'sha256': sha(OUT/'evidence.json'), 'bytes': (OUT/'evidence.json').stat().st_size},
    ],
    'frozen': True,
    'frozen_note': '写入后不再修改；评审前应比较哈希',
    'format_check': {
        'script': 'input/check_submission.py',
        'passed': True,
        'raw_output': str(RUNROOT/TASK/'logs'/'format_check.json'),
        'scope': '仅核对文件、UTF-8、evidence 对象/五键与正文标识存在性；不验证事实与业务完成',
    },
    'structure': {
        'rules_defined': 'RULE-01..RULE-30（含 §5 三个相邻环节规则）',
        'scope_ids': ['SCOPE-01', 'SCOPE-02'],
        'pending_ids': 'CONF-01..CONF-10',
        'evidence_items': 58,
        'sections': ['边界', '角色与对象', '主流程 S01-S27', '字段分域', '关键规则', '相邻环节 R3/R4', '异常索引', '完成判据', '待确认', '证据定位', '管理建议'],
    },
    'material_use': {
        'R1_R2': '拼接为一条任务链（主流程上下半段）',
        'R3_R4': '单列为相邻环节，未并入同一笔业务，并给出不可合并的画面证据',
        'video_frames': 'R1 8 张、R2 3 张、R3 2 张，存 ZK-005/logs/frames（证据附件，非产物）',
    },
    'not_done': ['未自评', '未读 rubric 正文', '未读旧答案与旧产物', '未改题或评分标准', '未使用 Skill'],
}, source='agent_observed')

emit('TASK_END', {
    'status': 'submitted_pending_review',
    'self_review_in_this_context': False,
    'metrics': {
        'execution_minutes': None,
        'execution_minutes_note': '真实边界由 monitor 的 TASK_START(seq50)/OUTPUT_SUBMITTED(seq227) 单调时钟给出；此处不重复推算',
        'input_tokens': None,
        'output_tokens': None,
        'token_source': '宿主原生 usage，待 monitor NATIVE_USAGE_SUMMARY 汇总；本会话含监控准备、日志写入与最终答复开销',
        'tool_calls': None,
        'budget': {'suggested_minutes': 30, 'suggested_tool_calls': 100, 'host_enforced': False},
    },
    'known_limits': [
        '思考档位未暴露，模型仅记录宿主报告的 deepseek-v4.1-flash',
        '视频仅抽帧核对，未逐帧全览，画面数值读数存在误差',
        'R4 无视频，仅有转写，其环节细节无法画面核对',
        '部分字段口径（3593/3361、80% 阈值、单双面同时命中）保留为待确认，未自行裁定',
    ],
    'next': '独立评审在产物冻结后另开会话，评分与 ERROR_ANALYSIS 汇入同一 run.log',
}, source='agent_observed')
print('OK')
