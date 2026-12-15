import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, r"D:\project\benchmark\tools")
import benchmark_runlog as rl

RUN_ROOT = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6")
LOG = RUN_ROOT / "run.log"
OUT = RUN_ROOT / "ZK-145" / "output"
NE = RUN_ROOT / "ZK-145" / "logs" / "native-execution"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 取提交时登记的哈希
submit_hashes = {}
task_end_seq = None
for line in LOG.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    r = json.loads(line)
    if r.get("task_id") == "ZK-145" and r.get("event") == "TASK_END":
        task_end_seq = r["seq"]
        for o in r["data"]["outputs"]:
            submit_hashes[Path(o["path"]).name] = o["sha256"]

integrity = {}
for name, h in submit_hashes.items():
    now = sha(OUT / name)
    integrity[name] = "unchanged" if now == h else "CHANGED"

summary = NE / "monitor_summary.json"
s = json.loads(summary.read_text(encoding="utf-8"))

data = {
    "trigger": "监控进程退出后的后台完成通知（task nZae92 completed, exit 0）引发的核对调用",
    "phase_after_stop": True,
    "original_snapshot_preserved": True,
    "snapshot_ref": {
        "path": str(summary),
        "sha256": sha(summary),
        "note": "原快照未被覆盖；监控于 MONITOR_AUTO_STOP(seq 3762)、NATIVE_USAGE_SUMMARY(3763)、TASK_METRICS(3764)、MONITOR_END 收尾",
    },
    "postprocess_calls": [
        "TaskOutput(nZae92) 读取监控退出码与 stdout 摘要",
        "列出 logs\\native-execution 目录并读取 monitor_summary.json 核对 scope/coverage/binding",
        "读取 run.log 统计本题事件数与去重情况",
        "重新计算 output 两个文件 sha256 与 TASK_END 记录比对",
    ],
    "postprocess_usage": {
        "input_tokens": None,
        "output_tokens": None,
        "missing_reason": "监控已停止，本段调用不在原快照内；宿主未提供可归属该次后处理的独立用量，不估算、不并入原执行快照",
    },
    "execution_metrics_unchanged": {
        "input_tokens": s["input_tokens"],
        "output_tokens": s["output_tokens"],
        "elapsed_seconds_start_to_submit": 80.4072641,
        "scope_note": "上述为专用会话已记录用量，含监控准备、日志追加、技能加载与最终回复开销，不代表剥离开销后的纯业务 Token；coverage=recorded_completions_only_not_billing_verified，不等于账单核对值",
        "call_attribution_note": "unique_recorded_usage_calls=72，models_reported_by_usage_calls 全部为 deepseek-v4.1-flash；observed_event_span_seconds=281.036 为事件跨度，非执行耗时",
    },
    "output_integrity_after_stop": integrity,
    "output_integrity_note": f"与 TASK_END(seq {task_end_seq}) 记录的 sha256 比对结果；停止后未再改动产物",
    "session_completion_verified": s.get("session_completion_verified"),
    "note": "本条只作后处理记录，不覆盖原快照，也不声称原快照覆盖停止后的全部调用",
}

item = rl.append(
    LOG,
    run_id="20261209-183334-69f85da6",
    agent="WorkBuddy",
    config_id="WB-DeepSeek-V41Flash-Later01-20261209",
    phase="execution",
    event="POSTPROCESS_USAGE",
    task_id="ZK-145",
    data=data,
    record_source="agent_observed",
)
print(json.dumps({"seq": item["seq"], "integrity": integrity}, ensure_ascii=False))
