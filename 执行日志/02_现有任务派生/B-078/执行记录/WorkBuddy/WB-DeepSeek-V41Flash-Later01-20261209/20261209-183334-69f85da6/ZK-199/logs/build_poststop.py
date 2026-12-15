import json
import subprocess
import sys

TASK = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-199"
LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\run.log"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
SUMMARY = TASK + r"\logs\native-execution\monitor_summary.json"


def append(event, phase, data):
    p = TASK + r"\logs\evt-" + event.lower().replace("_", "-") + "-post.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", TOOL, "append",
                        "--log", LOG, "--data", p, "--run-id", "20261209-183334-69f85da6",
                        "--agent", "WorkBuddy", "--config-id", "WB-DeepSeek-V41Flash-Later01-20261209",
                        "--phase", phase, "--event", event, "--task-id", "ZK-199"],
                       capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or "").strip()[:120], (r.stderr or "").strip()[:150])


append("POST_STOP_CHECK", "analysis", {
    "trigger": "监控进程自动停止后的完成通知（task K125ej completed）",
    "auto_stop_signal": "completed_assistant_message_with_usage",
    "auto_stop_source_line": 214,
    "submit_seq": 7044,
    "final_business_reply_captured": True,
    "final_reply_note": "第 214 行即本轮最终业务答复，位于 submit(seq 7044) 之后、停止之前，已进入快照",
    "usage_captured": True,
    "summary_ref": {"path": SUMMARY, "sha256": None},
    "summary_sha256_missing_reason": "本次未对 monitor_summary.json 单独取哈希；内容见同目录文件",
    "monitor_end_seq": 7330,
    "native_usage_summary_seq": 7328,
    "task_metrics_seq": 7329,
    "observed_request_ids": ["01a25ea16e8d748399fad401956b2cf9"],
    "task_attribution_accepted": True,
    "session_completion_verified": False,
    "finding": "自动停止按 submit + 终止回复 + usage 三条件触发，绑定请求唯一；停止标记不证明宿主/账单已完整落盘",
    "original_snapshot_preserved": True,
    "note": "未覆盖 monitor_summary.json 与 native.session.jsonl；后续若有追加另存新捕获",
})

append("POSTPROCESS_USAGE", "analysis", {
    "trigger": "监控停止后的后台完成通知引发的核对调用（TaskOutput 读取、summary 读取、事件追加与结构复查）",
    "phase_after_stop": True,
    "original_snapshot_preserved": True,
    "snapshot_ref": {"path": SUMMARY, "sha256": None},
    "snapshot_sha256_missing_reason": "未单独取哈希；原文件未修改",
    "recorded_snapshot_totals": {"input_tokens": 6117014, "output_tokens": 35826, "unique_recorded_usage_calls": 62},
    "included_in_snapshot": False,
    "scope": "postprocess_not_task_execution",
    "missing_reason": "后处理调用发生在监控停止之后，未被原快照覆盖；其用量未单独计量",
    "note": "后处理开销不计入逐题执行 Token；原快照不覆盖后续全部调用，也不据此推断漏采业务调用",
})
