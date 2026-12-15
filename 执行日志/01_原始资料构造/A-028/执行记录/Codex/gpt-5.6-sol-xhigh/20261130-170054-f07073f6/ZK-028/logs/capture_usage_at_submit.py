from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

sys.path.insert(0, r"D:\project\benchmark\tools")
from codex_session_stats import select_records, summarize

SOURCE = Path(r"C:\Users\Admin\.codex\sessions\2026\11\30\rollout-2026-11-30T20-33-52-01a22c72-8679-7d01-b84a-95ee28fb59f7.jsonl")
OUTPUT = Path(r"D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6\ZK-028\logs\usage-at-submit.json")
TURN_ID = "01a22c72-873f-7152-8e0d-ed196791681d"
BOUNDARY = datetime.fromisoformat("2026-11-30T12:51:09.698282+00:00")
START = datetime.fromisoformat("2026-11-30T12:37:07.386827+00:00")

def filtered(lower=None):
    kept = []
    for raw in SOURCE.read_text(encoding="utf-8-sig").splitlines():
        try:
            row = json.loads(raw)
            stamp = row.get("timestamp")
            if stamp:
                at = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                if at > BOUNDARY:
                    continue
                if lower and at < lower and row.get("type") not in {"session_meta", "turn_context"}:
                    continue
            kept.append(raw)
        except Exception:
            kept.append(raw)
    return ("\n".join(kept) + "\n").encode("utf-8")

summary, calls, events = summarize(select_records(filtered(), {TURN_ID}))
task_summary, task_calls, task_events = summarize(select_records(filtered(START), {TURN_ID}))
result = {
    "capture_boundary": BOUNDARY.isoformat(),
    "scope_note": "Bound turn from session start through OUTPUT_SUBMITTED; includes protocol setup and logging before TASK_START, excludes final reply and later auto-stop processing.",
    "summary": summary,
    "task_execution_window": {
        "start": START.isoformat(),
        "end": BOUNDARY.isoformat(),
        "scope_note": "Top-level per-response usage records whose native timestamps fall from TASK_START through OUTPUT_SUBMITTED. Session metadata is retained only to parse identity and is not added to usage.",
        "summary": task_summary,
        "last_event": task_events[-1] if task_events else None,
        "last_usage_call": task_calls[-1] if task_calls else None,
    },
    "last_event": events[-1] if events else None,
    "last_usage_call": calls[-1] if calls else None,
}
OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"output": str(OUTPUT), "turn_to_submit": {"input_tokens": summary["input_tokens"], "output_tokens": summary["output_tokens"], "cached_input_tokens": summary["cached_input_tokens"], "tool_calls": summary["recorded_tool_call_count"]}, "task_start_to_submit": {"input_tokens": task_summary["input_tokens"], "output_tokens": task_summary["output_tokens"], "cached_input_tokens": task_summary["cached_input_tokens"], "tool_calls": task_summary["recorded_tool_call_count"]}, "last_event": result["last_event"]}, ensure_ascii=False))
