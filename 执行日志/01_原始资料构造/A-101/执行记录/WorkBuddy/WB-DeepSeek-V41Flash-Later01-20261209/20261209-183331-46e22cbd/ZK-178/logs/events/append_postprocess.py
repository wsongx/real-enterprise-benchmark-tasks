import json, os, subprocess, sys, hashlib
from datetime import datetime, timezone, timedelta

TASK_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-178"
LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\run.log"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
EVT_DIR = os.path.join(TASK_ROOT, "logs", "events")
SUMMARY = os.path.join(TASK_ROOT, "logs", "native-execution", "monitor_summary.json")
CST = timezone(timedelta(hours=8))


def now():
    return datetime.now(CST).isoformat()


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def append(event, data, phase="execution"):
    p = os.path.join(EVT_DIR, event + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", LOG, "--data", p,
           "--run-id", "20261209-183331-46e22cbd", "--agent", "WorkBuddy",
           "--config-id", "WB-DeepSeek-V41Flash-Later01-20261209", "--phase", phase,
           "--event", event, "--task-id", "ZK-178"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or "").strip()[:110], (r.stderr or "").strip()[:200])


s = json.load(open(SUMMARY, encoding="utf-8"))
sum_sha = sha256(SUMMARY)

corr = {
    "corrects_seq": 7853,
    "field": "TASK_METRICS.execution.input_tokens / output_tokens",
    "previous_value": None,
    "previous_missing_reason": "本事件写入时监控尚未停止，原生 usage 汇总未生成",
    "now_available": {
        "input_tokens": s["input_tokens"],
        "output_tokens": s["output_tokens"],
        "unique_recorded_usage_calls": s["unique_recorded_usage_calls"],
        "recorded_tool_call_count": s["recorded_tool_call_count"],
        "duplicate_usage_rows_not_added": s["duplicate_usage_rows_not_added"]
    },
    "source": {
        "path": SUMMARY,
        "sha256": sum_sha,
        "locator": "monitor_summary.json: input_tokens / output_tokens / all_session_usage"
    },
    "scope": "dedicated_task_session_recorded_including_setup_logs_final_reply",
    "measurement_note": "专用执行会话的已记录用量，包含监控准备、九环节日志写入、技能状态查询与最终回复；不是已剥离采集开销的纯业务 Token。coverage=recorded_completions_only_not_billing_verified，session_completion_verified=false。",
    "auto_stop_evidence": s.get("auto_stop_evidence"),
    "observed_at": now()
}
append("CORRECTION", corr, phase="summary")

post = {
    "trigger": "监控自动停止后的后台完成通知（task djzrnc, exit 0）",
    "scope": "postprocess_after_monitor_stop",
    "what_happened": "通知到达后本会话读取 monitor_summary.json 并补写 CORRECTION/POSTPROCESS_USAGE，产生新的模型与工具调用。",
    "in_original_snapshot": False,
    "original_snapshot": {
        "path": os.path.join(TASK_ROOT, "logs", "native-execution", "native.session.jsonl"),
        "sha256": s["source"]["sha256"],
        "last_recorded_source_line": s.get("auto_stop_evidence", {}).get("source_line"),
        "note": "原快照不覆盖停止后的后续调用；不因源文件后续变长而改写原快照，也不把这些调用计入原业务成本。"
    },
    "tokens": {"value": None, "missing_reason": "后处理调用未单独汇总；若需精确值须另起一次只读补采，不与原快照相加。"},
    "observed_at": now()
}
append("POSTPROCESS_USAGE", post, phase="summary")
