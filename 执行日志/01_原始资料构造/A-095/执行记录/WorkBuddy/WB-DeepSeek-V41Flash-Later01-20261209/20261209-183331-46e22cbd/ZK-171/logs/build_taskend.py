import json, os

T = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-171'
OUT = T + r'\output'

task_end = {
    "status": "completed",
    "artifacts": [
        {"path": OUT + r'\handoff.md',
         "sha256": "3ccdff1387129e4f4c799debb5e03fa4dda01a390357e71154d44dc2c8d4b91b",
         "bytes": 4205},
        {"path": OUT + r'\decision.json',
         "sha256": "3358b2ce0cb6814d6fe8efa9860fd9e34eecc830fc1f266a75a516e27eb95a0a",
         "bytes": 110}
    ],
    "decision_summary": {
        "reconfirm": True,
        "thickness_trigger": True,
        "month_gate_blocks": False,
        "reconfirm_done": False
    },
    "start_seq": 5662,
    "submit_seq": 6747,
    "elapsed_seconds": 233.5,
    "unfinished_items": [
        "再确认的实际执行、记录签署与放行判定未在本次交接内完成（题面限定为工艺交接判定，材料中亦无已完成记录）"
    ],
    "self_review": "not_performed",
    "self_review_note": "本题按要求不自评、不打分；评分由独立上下文按本题 evaluator 完成。",
    "boundary_note": "TASK_START（seq 5662，2026-12-10T02:32:51Z）在首次读取 task.md 之前调用，早于任何业务材料读取；其后依次为技能加载与只读 status 查询、task.md 与三份 materials 读取、PDF 解析（CLI 失败后自写解析器）、成文、九环节日志写入、OUTPUT_SUBMITTED（seq 6747，02:36:45Z）。耗时 233.5s 含解析器编写调试与日志写入开销。",
    "condition_deviation_observed": {
        "field": "host_version",
        "registered_value": "5.11.0.1755",
        "observed_value": "5.12.0.4016",
        "source": "env WORKBUDDY_APP_VERSION / WORKBUDDY_RESOURCES_PATH（versions\\5.12.0.4016）",
        "model_field": "CODEBUDDY_CURRENT_MODEL_ID 未在本会话 env 中暴露；原生记录 model_reported=deepseek-v4.1-flash，与登记的 effective_model_id 一致",
        "handling": "未修改本轮 config 与 conditions_sha256（三会话需保持同一条件指纹 f2cebfbe…）；此处如实登记差异，供调度者判断是否需另立轮次。其余条件（host_kind、task_pack、task_pack_version、skill_policy）与登记一致。",
        "impact_on_this_task": "不影响本题业务判定；PDF 解析回退与技能 CLI 缺失可能与本机版本/组件下载状态有关。"
    },
    "class": "01",
    "archive_id": "A-095",
    "plan_note": "本会话只领取 ZK-171 一题；领取后 01 类 plan_remaining 为 22 题（ZK-172…ZK-201）。"
}

metrics = {
    "execution": {
        "elapsed_seconds": {
            "value": 233.5,
            "source": {"path": "run.log",
                       "locator": "seq 5662 TASK_START monotonic_ns=1730204976837500；seq 6747 OUTPUT_SUBMITTED monotonic_ns=1730438474791200"},
            "scope": "task_execution", "missing_reason": None},
        "input_tokens": {
            "value": None,
            "source": {"path": r"ZK-171\logs\native-execution", "locator": "monitor_summary.json / NATIVE_USAGE_SUMMARY（自动停止时生成）"},
            "scope": "task_execution",
            "missing_reason": "本题为专用会话，逐题 usage 由监控在最终回复落盘后自动停止时汇总；执行冻结时该汇总尚未生成，未提前填值。"},
        "output_tokens": {
            "value": None,
            "source": {"path": r"ZK-171\logs\native-execution", "locator": "monitor_summary.json / NATIVE_USAGE_SUMMARY（自动停止时生成）"},
            "scope": "task_execution",
            "missing_reason": "同上；专用会话 usage 含准备、日志与最终回复，不能直接当作纯业务 Token。"}
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本题未在本次会话评分；评分由独立上下文完成"},
        "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "未评分"},
        "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "未评分"}
    },
    "measurement_note": "执行耗时为 TASK_START 至 OUTPUT_SUBMITTED 的单调时钟差（233.50s），含材料读取、PDF 解析器编写与三次提取、技能加载与 status 查询、成文与九环节日志写入；不含监控准备（monitor watch 启动至 binding 核对）与最终回复落盘时间。监控随后写入的 TASK_METRICS（record_source=external_monitor）给出原生 usage 实测值，其口径为专用会话已记录调用之和，包含准备、日志与最终回复开销，不是已剥离开销的纯业务 Token。",
    "budget": {"limit_minutes": 30, "status": "within_budget_by_elapsed_marker",
               "note": "仅按外部标记的 233.5s 判断；Token 预算未知，未据此下结论"},
    "tool_call_note": "平台工具次数由监控按原生 function_call 记录，未在本条重复计数。"
}

os.makedirs(T + r'\logs\runlog-data', exist_ok=True)
for name, obj in (('08_TASK_END', task_end), ('09_TASK_METRICS', metrics)):
    p = T + r'\logs\runlog-data\%s.json' % name
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print(p)
