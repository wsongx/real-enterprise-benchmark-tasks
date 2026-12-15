import json, os

OUT = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\ZK-007\logs\payloads'


def write(name, data):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


write('005_run_start.json', {
    'run_id': '20261127-103141',
    'config_id': 'WB-DeepSeek-V41Flash',
    'agent_name': 'WorkBuddy',
    'host_version': '5.11.0.1755',
    'session_id': 'd8374c40-acf5-4454-8327-69771b7a9051',
    'run_root': r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141',
    'run_started_at_approx': '2026-11-27T10:31:41+08:00',
    'planned_task_ids': ['ZK-007', 'ZK-009', 'ZK-010', 'ZK-011', 'ZK-012', 'ZK-017', 'ZK-024', 'ZK-029'],
    'executed_in_this_session': ['ZK-007'],
    'record_source_note': '本轮开始时未即时写入 RUN_START，本条为提交后补记；logged_at 为实际写入时间，event_at 未知，不倒推为开始时刻',
})

write('095_correction_boundary.json', {
    'corrects_seq': 94,
    'correction_type': 'boundary_clarification',
    'finding': 'mark start 之前（10:31:43-10:31:49）已执行输入导出与 sha256 计算；首次业务材料正文读取发生在 mark start 之后',
    'detail': [
        {'time': '2026-11-27T10:31:43+08:00', 'action': 'prepare_task.py 导出 ZK-007/input（生成文件，未打开内容）'},
        {'time': '2026-11-27T10:31:46-49+08:00', 'action': 'find + sha256sum 遍历 input 计算文件哈希（字节级读取，正文未进入模型上下文）'},
        {'time': '2026-11-27T10:32:31+08:00', 'action': 'mark start（run.log seq 94，边界时间戳 02:32:31.809Z）'},
        {'time': '2026-11-27T10:32:35+08:00', 'action': '首次读取 task.md 与 materials_manifest.json 正文（原生 function_call 行 77/78）'},
    ],
    'interpretation': '按“正文进入模型请求”的口径，start 早于首次读题约 4 秒，elapsed_seconds 有效；按“字节被程序读取”的更严口径，start 之前已发生哈希读取，但该读取未展示任何内容，也未用于任何业务判断',
    'elapsed_seconds_status': 'retained_209.1697188_marker_to_marker',
    'excluded_from_elapsed': '导出与哈希约 52 秒（10:31:43-10:32:31），不计入 start→submit 区间',
    'reviewer_note': '两种口径均已列明，未修改原 TASK_START 记录；如需按更严口径，完整准备耗时应另计约 52 秒',
})

write('096_correction_toolcount.json', {
    'corrects_seq': 211,
    'correction_type': 'field_correction',
    'field': 'budget_status.tool_calls_used_approx',
    'old_value': 45,
    'new_value': {'total_in_session': 54, 'before_start': 26, 'after_start_until_submit': 27, 'after_submit': 1},
    'basis': '原生 JSONL function_call 记录逐条计数（含本次两条补记前的实际调用）',
    'note': '总量含准备、监控、日志写入与读取；宿主未暴露官方计数接口，此为原生记录计数，非宿主账单口径',
})
print('ok')
