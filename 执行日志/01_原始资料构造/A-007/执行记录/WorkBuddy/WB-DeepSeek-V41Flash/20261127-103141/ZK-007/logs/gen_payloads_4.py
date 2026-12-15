import json, os

OUT = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\ZK-007\logs\payloads'
SUMMARY_SHA = 'dc82cc9d5887a56fa6ab8dd7b23cb6c2dc9fd5fbff1eed4fe3560a095ed0a526'
SUMMARY_PATH = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\ZK-007\logs\native-execution\monitor_summary.json'


def write(name, data):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


write('097_correction_model.json', {
    'corrects_seq': 168,
    'correction_type': 'field_correction',
    'field': 'model.request_model_id / model.effective_model_id',
    'old_value': None,
    'new_value': {
        'effective_model_id': 'deepseek-v4.1-flash',
        'evidence': 'monitor_summary.json 的 models_reported_by_usage_calls = {"deepseek-v4.1-flash": 49}，49/49 条已记录 usage 调用均为该 ID',
        'request_model_id': None,
        'request_model_id_missing_reason': '宿主未在原生记录中区分“请求模型”与“生效模型”，仅暴露实际计费调用所用模型',
        'thinking_strength': None,
        'thinking_strength_missing_reason': '原生记录仍未暴露思考档位',
    },
    'source': {'path': SUMMARY_PATH, 'sha256': SUMMARY_SHA},
    'note': 'CONFIG_SNAPSHOT 写入时会话尚无 assistant 调用，模型字段为 null 并已说明原因；本条用 stop 后的原生汇总补上实际模型 ID，config_id 标签仍不冒充该 ID',
})

write('098_correction_metrics.json', {
    'corrects_seq': 212,
    'correction_type': 'field_supersede',
    'field': 'execution.input_tokens / execution.output_tokens',
    'old_value': {'input_tokens': None, 'output_tokens': None},
    'new_value': {
        'input_tokens': 4548331,
        'output_tokens': 57004,
        'unique_recorded_usage_calls': 49,
        'superseded_by_seq': 244,
        'scope': 'task_execution',
        'scope_note': '专用会话的已记录总量，含监控准备、日志写入与最终回复，非纯业务 Token；不得标成已剥离采集开销',
        'coverage': 'recorded_completions_only_not_billing_verified',
        'session_completion_verified': False,
    },
    'source': {'path': SUMMARY_PATH, 'sha256': SUMMARY_SHA},
    'unchanged': {
        'execution.elapsed_seconds': 209.1697188,
        'elapsed_basis': 'TASK_START seq94 → OUTPUT_SUBMITTED seq194 的外部标记区间',
        'range_mismatch_note': 'Token 覆盖整个专用会话（含准备与最终回复），耗时只覆盖 start→submit，两者起止范围不同，效率比较前需统一口径',
    },
})

write('099_correction_stop_path.json', {
    'corrects_seq': 245,
    'correction_type': 'capture_completion_note',
    'finding': '监控由会话后台 shell 回收触发收尾，不是用户手工执行 stop；采集已完整覆盖到最后一条业务答复',
    'detail': [
        {'time': '2026-11-27T10:37:16+08:00', 'action': 'STOP.request 写入（独占创建），监控进入收尾'},
        {'time': '2026-11-27T10:37:18+08:00', 'action': '写入 monitor_summary.json、NATIVE_USAGE_SUMMARY、TASK_METRICS、MONITOR_END，进程退出码 0'},
        {'time': '2026-11-27T1036:59+08:00', 'action': '快照最后一行 message/assistant（含 usage），即本次最终业务答复'},
    ],
    'verification': {
        'last_native_line_type': 'message/assistant',
        'last_native_timestamp': '2026-11-27T10:36:59.228+08:00',
        'usage_present_in_last_message': True,
        'snapshot_bytes': 773161,
        'snapshot_sha256': '3dfc4fe7608e4a27236f538e5326fa501d5039961bd0f90df230006ac3a4ea8f',
    },
    'operational_note': 'stop 以独占方式创建 STOP.request，目录内已存在该文件，重复执行 stop 会因文件已存在而报错；本轮无需再次执行 stop，改为核对 monitor_summary.json 即可',
    'not_claimed': '停止标记与静默均不能证明宿主/账单已完整落盘；session_completion_verified 仍为 false',
})
print('ok')
