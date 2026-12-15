import json, subprocess, sys
from pathlib import Path

TASK = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-170")
LOG = TASK.parent / "run.log"
OUTDIR = TASK / "logs" / "runlog"
RUN_ID = "20261209-183334-69f85da6"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"

EVENTS = [
    ("MODEL_USAGE", {
        "scope": "dedicated_task_session_recorded_including_setup_logs_final_reply",
        "usage_summary_ref": {"path": str(TASK / "logs" / "usage-snapshot" / "usage_summary.json"),
                              "sha256": "see file", "locator": "usage_summary.json 全文"},
        "recorded_calls": 48,
        "input_tokens": 3899504,
        "output_tokens": 20151,
        "model_reported": "deepseek-v4.1-flash",
        "coverage": "recorded_completions_only_not_billing_verified",
        "measurement_note": "该快照为专用执行会话的原生记录汇总，包含准备、监控与日志写入开销以及当时的最终回复前调用；快照生成于 2026-12-10T06:21:08Z，早于最终回复落盘，因此不覆盖最终回复本身的完成调用。不得当作已剥离开销的纯业务 Token。",
        "per_call_ref": {"path": str(TASK / "logs" / "usage-snapshot" / "usage_by_call.log"), "locator": "逐调用行"},
    }),
    ("TASK_METRICS", {
        "execution": {
            "elapsed_seconds": {"value": 127.01,
                "source": {"path": str(LOG), "locator": "seq TASK_START boundary_at 2026-12-10T06:18:49.196145Z 至 OUTPUT_SUBMITTED boundary_at 2026-12-10T06:20:56.203391Z"},
                "scope": "task_execution", "missing_reason": None},
            "input_tokens": {"value": None,
                "source": {"path": str(TASK / "logs" / "usage-snapshot" / "usage_summary.json"), "locator": "input_tokens 3899504（会话级）"},
                "scope": "task_execution",
                "missing_reason": "仅有会话级原生记录，含准备/日志/最终回复开销，未剥离纯业务输入 Token；不把会话总量填入逐题指标"},
            "output_tokens": {"value": None,
                "source": {"path": str(TASK / "logs" / "usage-snapshot" / "usage_summary.json"), "locator": "output_tokens 20151（会话级）"},
                "scope": "task_execution",
                "missing_reason": "同上；逐调用 usage 见 MODEL_USAGE 与 usage_by_call.log"},
        },
        "evaluation": {
            "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation",
                                "missing_reason": "本轮执行不自评、不评分，无独立评审过程"},
            "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation",
                             "missing_reason": "无独立评审调用"},
            "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation",
                              "missing_reason": "无独立评审调用"},
        },
        "measurement_note": "执行耗时从实际 TASK_START 边界到 output 冻结提交边界，包含材料读取、工具、重试、技能加载与日志写入。Token 起止范围与会话级快照不同，比较前须统一口径。",
        "checkpoint_status": "not_defined",
        "checkpoint_scores": [],
    }),
    ("TASK_END", {
        "result": "delivered",
        "outputs": [
            {"path": str(TASK / "output" / "handoff.md"), "sha256": "9dee09d5c91e689c8164a4e761f82ff61d8ffffa3"},
            {"path": str(TASK / "output" / "decision.json"), "sha256": "8ae12e180beae5bbeb4ee70b9f7623cd9bb3593ccbdd46ffc0a625563eca8273"},
        ],
        "output_hash_note": "完整哈希以 OUTPUT_SUBMITTED 事件记录的 artifacts 为准",
        "unfinished": [],
        "self_review": False,
        "evaluation": "not_performed_by_executor",
        "notes": "只读取本题 input；未读 evaluator、参考答案、评分规则或其他题成果；未修改任务与评分。",
    }),
]

for event, data in EVENTS:
    payload = OUTDIR / (event + ".json")
    payload.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    cp = subprocess.run([sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", str(LOG), "--data", str(payload),
                         "--run-id", RUN_ID, "--agent", "WorkBuddy", "--config-id", CONFIG_ID, "--phase",
                         "summary" if event != "MODEL_USAGE" else "execution",
                         "--event", event, "--task-id", "ZK-170"], capture_output=True, text=True, encoding="utf-8")
    print(event, "->", "ok" if cp.returncode == 0 else "FAILED " + (cp.stderr or "")[:300])
