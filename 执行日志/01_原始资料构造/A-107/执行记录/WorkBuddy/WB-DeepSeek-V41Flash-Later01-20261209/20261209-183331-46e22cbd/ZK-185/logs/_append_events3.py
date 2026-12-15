import json, subprocess, sys, os

ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
TASK = "ZK-185"
LOG = os.path.join(ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261209-183331-46e22cbd"
CFG = "WB-DeepSeek-V41Flash-Later01-20261209"
TMP = os.path.join(ROOT, TASK, "logs", "_payload")
os.makedirs(TMP, exist_ok=True)


def append(event, data):
    p = os.path.join(TMP, event + "_post.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", p, "--run-id", RUN_ID,
           "--agent", "WorkBuddy", "--config-id", CFG,
           "--phase", "execution", "--event", event, "--task-id", TASK]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "rc=", r.returncode, (r.stdout or "").strip()[:140], (r.stderr or "").strip()[:200])


correction = {
    "corrects_seq": 10079,
    "field": "data.execution.input_tokens / output_tokens",
    "reason": "seq 10079 由本会话在监控停止前写入，token 记为 null 并注明待汇总；监控自动停止后于 seq 10282 写入带原生汇总值的 TASK_METRICS，故以 10282 为用量权威记录",
    "authoritative_record": {
        "seq": 10282,
        "record_source": "external_monitor",
        "summary_sha256": "7f8d46b6d71be33c121584a4792bb325b6d3084fc7157aa08a7f867982642f6c",
        "input_tokens": 4493090,
        "output_tokens": 24659,
        "unique_recorded_usage_calls": 53,
        "models_reported": {"deepseek-v4.1-flash": 53},
        "scope": "task_execution",
        "coverage": "recorded_completions_only_not_billing_verified",
        "session_completion_verified": False,
        "task_attribution_accepted": True,
        "task_attribution_basis": "caller_declared_mapping_not_technical_isolation"
    },
    "measurement_note": "该 4493090/24659 是专用会话的原生已记录用量，包含监控准备、日志写入、PDF 抽取工具往返与最终回复，不等于已剥离开销的纯业务 Token；不得作为纯业务成本比较；elapsed_seconds 仍以外部标记 94.018 s 为准，事件跨度 200.9 s 与监控墙钟 177.3 s 均不代表任务耗时",
    "note": "不改动 output 与业务结论；原 10079 保留，不删除"
}

postprocess = {
    "stage": "postprocess_after_auto_stop",
    "trigger": "监控自动停止后的后台完成通知触发了本会话的后处理回复",
    "actions": [
        "读取 monitor_summary.json 与 NATIVE_USAGE_SUMMARY（seq 10281）",
        "核对 MONITOR_AUTO_STOP 证据：signal=completed_assistant_message_with_usage、source_line=164、submit_seq=10032",
        "登记 CORRECTION 与 POSTPROCESS_USAGE 各一条"
    ],
    "usage": {
        "input_tokens": None,
        "output_tokens": None,
        "missing_reason": "后处理调用的原生 usage 在本会话结束前未取得汇总；若需计量应在监控停止后另起新采集，不与原快照相加"
    },
    "boundary_note": "原快照覆盖到 2026-12-10T03:11:16Z 的终局回复与 usage；此后调用属后处理，不覆盖原快照，也不计入原快照的业务成本",
    "session_completion_verified": False
}

append("CORRECTION", correction)
append("POSTPROCESS_USAGE", postprocess)
