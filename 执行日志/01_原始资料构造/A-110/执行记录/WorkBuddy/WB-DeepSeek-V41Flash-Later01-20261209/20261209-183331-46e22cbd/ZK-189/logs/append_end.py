import json, subprocess, os

ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
TASK = "ZK-189"
TR = os.path.join(ROOT, TASK)
LOG = os.path.join(ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
EV = os.path.join(TR, "logs", "events")

events = {}

events["TASK_METRICS"] = {
    "execution": {
        "elapsed_seconds": {
            "value": 70.297,
            "source": {"path": "run.log", "locator": "seq 9536 TASK_START boundary_at 03:08:50.991310Z -> seq 10031 OUTPUT_SUBMITTED boundary_at 03:10:01.287984Z"},
            "basis": "两个外部标记的单调时钟差；不含监控启动前准备、也不含提交后的报告撰写与归档"
        }
    },
    "tokens": {
        "status": "unknown_pending_monitor_summary",
        "note": "原生 usage 汇总由监控在自动停止后写入 NATIVE_USAGE_SUMMARY/TASK_METRICS；本事件不预估、不填 0。"
    },
    "budget": {"limit": "30 分钟 / 100 次工具调用", "used": "未由宿主强制计数；本次工具调用次数见 run.log 原生 TOOL_RESULT 索引"}
}

events["TASK_END"] = {
    "boundary_at": "2026-12-10T03:10:01.287984+00:00",
    "output_frozen": True,
    "artifacts": [
        {"path": "output/handoff.md", "sha256": "0b5f43e90c4ab683295643da8ad97dcf894c1147351c809de997247c5c6209a6", "bytes": 2838},
        {"path": "output/decision.json", "sha256": "0b6f1567066653b54e40c9e23ea78d5de057fbdb418bba7173ad32d2ff7d7af6", "bytes": 126}
    ],
    "deliverable_summary": "decision.json: separate=false, traveler_stays_with_wafers=true, office_hold_allowed=false, separation_recorded=false；handoff.md 引 Q/ZKHW-QP-025 6.2.1/6.2.2/6.4.5/6.6.3 说明随工单不得与晶圆分离。",
    "self_scored": False,
    "note": "未自评、未改任务与评分；output 冻结后不再修改。"
}

for name, data in events.items():
    p = os.path.join(EV, name + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    r = subprocess.run(["python", "-B", "-X", "utf8", TOOL, "append", "--log", LOG, "--data", p,
                        "--run-id", "20261209-183331-46e22cbd", "--agent", "WorkBuddy",
                        "--config-id", "WB-DeepSeek-V41Flash-Later01-20261209",
                        "--phase", "execution", "--event", name, "--task-id", TASK],
                       capture_output=True, text=True, encoding="utf-8")
    print(name, r.returncode, (r.stdout or "").strip()[:90], (r.stderr or "").strip()[:150])
