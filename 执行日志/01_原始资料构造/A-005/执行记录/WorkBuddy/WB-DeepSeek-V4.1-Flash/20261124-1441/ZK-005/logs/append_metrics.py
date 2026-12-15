"""补齐配套资源与 TASK_METRICS（用量以 mark 真实边界为准，Token 待停止后汇总）。"""
import sys
from pathlib import Path

sys.path.insert(0, r'D:\project\benchmark\tools')
import benchmark_runlog as R  # noqa: E402

RUNROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V4.1-Flash\20261124-1441')
LOG = RUNROOT/'run.log'
COMMON = dict(run_id='20261124-1441', agent='WorkBuddy', config_id='WB-DeepSeek-V4.1-Flash',
              phase='execution', task_id='ZK-005')

T0 = 362718151584000
T1 = 363040996979200
ELAPSED = round((T1-T0)/1e9, 3)


def emit(event, data, source='agent_observed'):
    item = R.append(LOG, event=event, data=data, record_source=source, **COMMON)
    print(event, 'seq', item['seq'])


emit('RESOURCE_READ', {
    'resource': 'input/evidence.template.json',
    'purpose': '对齐 evidence 五键结构（ref_id/claim/source/locator/kind）',
    'sha256': R.digest(RUNROOT/'ZK-005'/'input'/'evidence.template.json'),
})
emit('RESOURCE_READ', {
    'resource': 'ZK-005/logs/frames/R1_*.jpg（8 张）、R2_*.jpg（3 张）、R3_*.jpg（2 张）',
    'purpose': '自 R1/R2/R3 原录制抽帧，核对画面字段、行列与编辑阶段；为本轮抽取的证据附件，非原生成物',
    'tool': 'ffmpeg -ss <相对播放秒> -frames:v 1',
    'limitation': '仅抽帧核对，未逐帧全览；画面数值读数存在辨认误差',
})
emit('RESOURCE_READ', {
    'resource': 'input/materials_manifest.json 内 8 项 sha256',
    'purpose': '导出后逐一比对，确认材料未被改写',
    'result': '一致',
    'limitation': '哈希一致只证明文件未变，不证明内容真实或充分',
})

emit('TASK_METRICS', {
    'execution': {
        'elapsed_seconds': {
            'value': ELAPSED,
            'source': 'workbuddy_monitor mark TASK_START(seq50, monotonic_ns=362718151584000) -> OUTPUT_SUBMITTED(seq227, monotonic_ns=363040996979200)，单调时钟差',
            'scope': 'task_execution',
            'note': 'TASK_START 早于首次读取 task.md/materials；提交后未再修改产物。不含本会话 ending 回复与停止采集',
        },
        'input_tokens': {
            'value': None,
            'missing_reason': '会话级 usage 需在 stop 后由 NATIVE_USAGE_SUMMARY 汇总；该会话含监控准备、日志写入、抽帧与最终答复开销，无法可靠剥离为纯业务输入，故不填数值',
            'source': 'native_usage_summary_pending_stop',
            'scope': 'session_including_monitoring',
        },
        'output_tokens': {
            'value': None,
            'missing_reason': '同上：停止采集前无法取得最终 usage；会话级输出无法拆分为本题纯业务输出',
            'source': 'native_usage_summary_pending_stop',
            'scope': 'session_including_monitoring',
        },
    },
    'evaluation': {
        'elapsed_seconds': {
            'value': None,
            'missing_reason': '本轮按指令不自评，评审将在产物冻结后另开会话进行，届时另行汇入',
            'source': 'not_measured_by_design',
            'scope': 'task_evaluation',
        },
        'input_tokens': {
            'value': None,
            'missing_reason': '评审会话尚未开始',
            'source': 'not_measured_by_design',
            'scope': 'task_evaluation',
        },
        'output_tokens': {
            'value': None,
            'missing_reason': '评审会话尚未开始',
            'source': 'not_measured_by_design',
            'scope': 'task_evaluation',
        },
    },
    'budget': {'suggested_minutes': 30, 'suggested_tool_calls': 100, 'host_enforced': False,
               'observed_minutes': round(ELAPSED/60, 2)},
    'checkpoint_status': 'not_defined',
    'checkpoint_scores': [],
    'business_validation': 'pending',
}, source='agent_observed')
print('OK')
