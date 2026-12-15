"""ZK-193 监控停止后的后处理记录。

- TASK_METRICS 定稿：改用监控自动停止后的 monitor_summary.json（seq 7072 NATIVE_USAGE_SUMMARY 同源）。
- CORRECTION：说明 seq 6883 的预快照值被定稿值取代，两者不叠加。
- 不覆盖原快照，不重写历史行。
"""
import json
import os
import subprocess
import sys

RUN_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6"
TASK = "ZK-193"
LOG = os.path.join(RUN_ROOT, "run.log")
TASK_ROOT = os.path.join(RUN_ROOT, TASK)
SUMMARY = os.path.join(TASK_ROOT, "logs", "native-execution", "monitor_summary.json")
PRE = os.path.join(TASK_ROOT, "logs", "usage-snapshot-prefinal", "usage_summary.json")
PAYLOAD_DIR = os.path.join(TASK_ROOT, "logs", "runlog-payloads")
RUN_ID = "20261209-183334-69f85da6"
AGENT = "WorkBuddy"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"

with open(SUMMARY, encoding="utf-8") as fh:
    S = json.load(fh)

IN_TOK = S["input_tokens"]
OUT_TOK = S["output_tokens"]
CALLS = S["unique_recorded_usage_calls"]
SUMMARY_SHA = "0adde6daba0407ebc8d2e0ac4c2e8b9a6618c54081fb86e92bf1800493e3a5a1"

EVENTS = [
    ("execution", "TASK_METRICS", {
        "execution": {
            "elapsed_seconds": {
                "value": 57.6156144,
                "source": {"path": LOG, "locator": "seq 6365 TASK_START 至 seq 6749 OUTPUT_SUBMITTED 的 monotonic_ns 差"},
                "scope": "task_execution",
                "missing_reason": None,
            },
            "input_tokens": {
                "value": IN_TOK,
                "source": {"path": SUMMARY, "locator": f"input_tokens；{CALLS} 次已记录调用；aggregation_valid_for_recorded_calls=true；同源 seq 7072 NATIVE_USAGE_SUMMARY"},
                "scope": "task_execution",
                "scope_caveat": "dedicated_task_session_recorded_including_setup_logs_final_reply：包含准备监控、绑定、写日志与最终回复，不是已剥离采集开销的纯业务 Token",
                "missing_reason": None,
            },
            "output_tokens": {
                "value": OUT_TOK,
                "source": {"path": SUMMARY, "locator": f"output_tokens；{CALLS} 次已记录调用；同一份 monitor_summary.json"},
                "scope": "task_execution",
                "scope_caveat": "同上；与 input_tokens 同一快照，不叠加预快照",
                "missing_reason": None,
            },
        },
        "evaluation": {
            "elapsed_seconds": {"value": None, "source": None, "scope": "task_evaluation", "missing_reason": "本会话为执行会话，未进行评审"},
            "input_tokens": {"value": None, "source": None, "scope": "task_evaluation", "missing_reason": "评审尚未开始"},
            "output_tokens": {"value": None, "source": None, "scope": "task_evaluation", "missing_reason": "评审尚未开始"},
        },
        "measurement_note": (
            "Token 为监控 --stop-after-response 自动停止后生成的 monitor_summary.json 定稿值，"
            "scope 为本题专用会话已记录调用，含准备监控、绑定、写日志与最终回复，"
            "不标成已剥离开销的纯业务 Token。session_completion_verified 仍为 false，"
            "不代表账单完整。预快照 logs\\usage-snapshot-prefinal 仅作提交前观察，不与定稿相加。"
            "elapsed_seconds 只由外部标记界定，不含监控准备阶段；监控进程实际运行 166.32 s，"
            "按 monitor_wall_is_task_elapsed=false 不当作任务耗时。"
        ),
        "checkpoint_status": "not_defined",
        "checkpoint_scores": [],
    }),
    ("execution", "CORRECTION", {
        "corrected_event": "TASK_METRICS",
        "corrected_seq": 6883,
        "reason": (
            "seq 6883 的 execution.input_tokens / output_tokens 取自提交后、最终回复前的 usage 预快照"
            "（logs\\usage-snapshot-prefinal，26 次调用），并非监控定稿值；且 scope 标为"
            "dedicated_task_session_recorded_including_setup_logs_final_reply，被结构检查判为会话级用量。"
            "监控按 --stop-after-response 自动停止后生成的 monitor_summary.json（seq 7072 同源）为定稿记录，"
            "调用数 43、Token 均高于预快照。"
        ),
        "corrections": [
            {"field": "execution.input_tokens.value", "from": 1626193, "to": IN_TOK},
            {"field": "execution.output_tokens.value", "from": 11983, "to": OUT_TOK},
            {"field": "execution.input_tokens.source.path", "from": PRE, "to": SUMMARY},
            {"field": "execution.output_tokens.source.path", "from": PRE, "to": SUMMARY},
            {"field": "execution.input_tokens.scope", "from": "dedicated_task_session_recorded_including_setup_logs_final_reply", "to": "task_execution"},
            {"field": "execution.output_tokens.scope", "from": "dedicated_task_session_recorded_including_setup_logs_final_reply", "to": "task_execution"},
        ],
        "unchanged": ["execution.elapsed_seconds（外部标记界定，未受监控停止影响）", "output 文件与 OUTPUT_SUBMITTED 哈希"],
        "preserved_evidence": {
            "prefinal_snapshot": {"path": PRE, "note": "保留原样，不覆盖、不删除"},
            "final_snapshot": {"path": SUMMARY, "sha256": SUMMARY_SHA},
        },
        "basis": "monitor_summary.json 与 seq 7067 MONITOR_AUTO_STOP、seq 7072 NATIVE_USAGE_SUMMARY 互相印证",
    }),
]


def main():
    os.makedirs(PAYLOAD_DIR, exist_ok=True)
    for phase, event, data in EVENTS:
        payload = os.path.join(PAYLOAD_DIR, "post_" + event + ".json")
        with open(payload, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        cmd = [
            sys.executable, "-B", "-X", "utf8", TOOL, "append",
            "--log", LOG, "--data", payload, "--run-id", RUN_ID,
            "--agent", AGENT, "--config-id", CONFIG_ID,
            "--phase", phase, "--event", event, "--task-id", TASK,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if res.returncode != 0:
            print("FAIL", event, res.returncode, res.stderr.strip()[:400])
            return 1
        print("OK", event, res.stdout.strip()[:150])
    return 0


if __name__ == "__main__":
    sys.exit(main())
