import json, subprocess, sys
from pathlib import Path

TASK = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-170")
LOG = TASK.parent / "run.log"
OUTDIR = TASK / "logs" / "runlog"
RUN_ID = "20261209-183334-69f85da6"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"

existing = set()
for line in LOG.read_text(encoding="utf-8").splitlines():
    try:
        r = json.loads(line)
    except Exception:
        continue
    if r.get("task_id") == "ZK-170":
        existing.add(r.get("event"))

EVENTS = [
    ("CORRECTION", {
        "corrects_seq": [6125, 6123],
        "basis": "监控器自动停止后写入的 seq 6263 TASK_METRICS 与 6262 NATIVE_USAGE_SUMMARY（monitor_summary.json，sha256 3f2d9c34b5361378029fc06dc165eb16198dbaae046cf8fc94872317c2adac1a）",
        "statements": [
            "同一 task 存在两条 TASK_METRICS：seq 6125 为执行者在监控停止前写入、Token 记 null；seq 6263 为监控器收尾写入、含实际记录值。以 6263 为准，6125 的 null 不是最终值。",
            "seq 6263 的 input_tokens=5345958、output_tokens=29011 为专用执行会话的已记录完成量，口径是 dedicated_task_session_recorded_including_setup_logs_final_reply，包含准备、监控、日志写入与最终回复开销，不等于剥离后的纯业务 Token。",
            "seq 6123 的 MODEL_USAGE 快照（48 次调用、input 3899504、output 20151）生成于最终回复之前，保留原样不覆盖；它与 6263 的差异来自最终回复及其后的收尾调用，两者不可相加。",
            "elapsed_seconds=127.0072244 仍以 TASK_START 边界至 OUTPUT_SUBMITTED 边界为准，不采用监控墙钟（224.57 s，含启动等待与收尾）。",
        ],
        "record_source": "agent_observed",
    }),
    ("POSTPROCESS_USAGE", {
        "trigger": "监控进程 dYUkhN 停止后的后台完成通知（自动停止信号 completed_assistant_message_with_usage）",
        "post_process_calls": [
            "读取后台任务输出（monitor_status=stopped，task_attribution_accepted=true）",
            "读取 logs/native-execution/monitor_summary.json 与 run.log 收尾事件（MONITOR_AUTO_STOP 6257、NATIVE_USAGE_SUMMARY 6262、TASK_METRICS 6263、MONITOR_END 6264）",
            "追加本条 CORRECTION 与 POSTPROCESS_USAGE 事件",
        ],
        "elapsed_seconds": {"value": None, "source": {"path": str(LOG), "locator": "MONITOR_END seq 6264 logged_at 2026-12-10T06:22:15.074087Z 之后的调用"},
                            "scope": "task_postprocess",
                            "missing_reason": "后处理起止仅由日志写入时刻界定，未单独计时"},
        "input_tokens": {"value": None, "source": {"path": str(TASK / "logs" / "native-execution" / "monitor_summary.json"), "locator": "all_session_usage"},
                         "scope": "task_postprocess",
                         "missing_reason": "会话级记录无法按调用切分出后处理部分；不把会话总量摊入后处理"},
        "output_tokens": {"value": None, "source": {"path": str(TASK / "logs" / "native-execution" / "monitor_summary.json"), "locator": "all_session_usage"},
                          "scope": "task_postprocess",
                          "missing_reason": "同上"},
        "original_snapshot_untouched": True,
        "note": "原快照 monitor_summary.json（60 次调用 / 5345958 / 29011）保持原样，本条不修改也不覆盖；后处理调用发生在其统计截止之后，故原快照不覆盖这些调用。",
    }),
]

for event, data in EVENTS:
    if event in existing:
        print(event, "-> skipped_exists")
        continue
    payload = OUTDIR / (event + ".json")
    payload.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    cp = subprocess.run([sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", str(LOG), "--data", str(payload),
                         "--run-id", RUN_ID, "--agent", "WorkBuddy", "--config-id", CONFIG_ID, "--phase", "summary",
                         "--event", event, "--task-id", "ZK-170"], capture_output=True, text=True, encoding="utf-8")
    print(event, "->", "ok" if cp.returncode == 0 else "FAILED " + (cp.stderr or "")[:300])
