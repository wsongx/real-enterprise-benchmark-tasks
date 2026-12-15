import json, subprocess, sys, os, hashlib
from datetime import datetime

ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
TASK = "ZK-185"
LOG = os.path.join(ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261209-183331-46e22cbd"
CFG = "WB-DeepSeek-V41Flash-Later01-20261209"
TMP = os.path.join(ROOT, TASK, "logs", "_payload")
os.makedirs(TMP, exist_ok=True)


def append(event, data, phase="execution"):
    p = os.path.join(TMP, event + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", p, "--run-id", RUN_ID,
           "--agent", "WorkBuddy", "--config-id", CFG,
           "--phase", phase, "--event", event, "--task-id", TASK]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "rc=", r.returncode, (r.stdout or "").strip()[:160], (r.stderr or "").strip()[:200])


rows = [json.loads(l) for l in open(LOG, encoding="utf-8") if l.strip()]
start = [r for r in rows if r.get("task_id") == TASK and r["event"] == "TASK_START"]
sub = [r for r in rows if r.get("task_id") == TASK and r["event"] == "OUTPUT_SUBMITTED" and r.get("record_source") == "external_marker"]
s = start[-1]
u = sub[-1]
s_at = s["data"]["boundary_at"]
u_at = u["data"]["boundary_at"]
elapsed = (datetime.fromisoformat(u_at) - datetime.fromisoformat(s_at)).total_seconds()

arts = []
for a in u["data"]["artifacts"]:
    p = a["path"]
    arts.append({"path": p, "sha256": a["sha256"], "bytes": os.path.getsize(p)})

task_end = {
    "boundary_at": u_at,
    "output_frozen": True,
    "artifacts": arts,
    "unfinished": [
        "未自评、未评分（按规则由独立上下文评审）",
        "未联系客户或供方，未生成或发送任何对外文件（题面约束）",
        "未改动任何原件；未补填、代签或倒签任何审批单据",
        "zkhw-enterprise-data 归档启用状态未在本会话核对，未向飞书写入记录",
    ],
    "note": "TASK_END 在最终回复落盘前登记；最终回复与 usage 的收尾由监控器自动停止处理，监控停止后的后台通知若触发新调用属后处理，另计，不覆盖原快照",
}

metrics = {
    "execution": {
        "elapsed_seconds": {
            "value": round(elapsed, 3),
            "source": {"path": "run.log", "locator": "seq %d TASK_START %s -> seq %d OUTPUT_SUBMITTED %s" % (s["seq"], s_at, u["seq"], u_at)},
            "scope": "task_execution",
            "missing_reason": None,
        },
        "input_tokens": {
            "value": None,
            "source": {"path": os.path.join(TASK, "logs", "native-execution", "monitor_summary.json"), "locator": "原生 usage 汇总（自动停止后写入）"},
            "scope": "task_execution",
            "missing_reason": "执行阶段未取得可归属逐题的纯业务 Token；会话级原生 usage 由 NATIVE_USAGE_SUMMARY 在监控停止后给出，且包含监控准备、日志写入与最终回复开销，不能当作已剥离开销的纯业务 Token",
        },
        "output_tokens": {
            "value": None,
            "source": {"path": os.path.join(TASK, "logs", "native-execution", "monitor_summary.json"), "locator": "原生 usage 汇总（自动停止后写入）"},
            "scope": "task_execution",
            "missing_reason": "同上；MODEL_USAGE 仅为暂存观察，最终以 NATIVE_USAGE_SUMMARY/TASK_METRICS 判断汇总是否有效",
        },
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本会话不评分；评审在独立上下文进行"},
        "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "评审未开始"},
        "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "评审未开始"},
    },
    "measurement_note": "执行耗时=外部 mark start 到 mark submit 的真实边界，含材料读取、工具、技能与日志开销；会话级原生 usage 含监控准备、日志与最终回复，不能当作纯业务 Token；不按产物 mtime 或事件跨度倒推",
    "checkpoint_status": "not_defined",
    "checkpoint_scores": [],
}

append("TASK_END", task_end)
append("TASK_METRICS", metrics)
print("elapsed", elapsed)
