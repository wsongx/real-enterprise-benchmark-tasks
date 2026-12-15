import json, os, subprocess, sys
from datetime import datetime, timezone, timedelta

TASK_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-178"
LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\run.log"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261209-183331-46e22cbd"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
AGENT = "WorkBuddy"
TASK = "ZK-178"
EVT_DIR = os.path.join(TASK_ROOT, "logs", "events")
CST = timezone(timedelta(hours=8))


def now():
    return datetime.now(CST).isoformat()


def append(event, data, phase="execution"):
    p = os.path.join(EVT_DIR, event + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", p, "--run-id", RUN_ID, "--agent", AGENT,
           "--config-id", CONFIG_ID, "--phase", phase, "--event", event,
           "--task-id", TASK]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or "").strip()[:110], (r.stderr or "").strip()[:200])


err = {
    "error_id": "ERR-TOOL-01",
    "stage": "读取 PDF 业务材料",
    "tool": "workbuddy-pdf scripts/run.sh",
    "command": "sh <skill_dir>/scripts/run.sh --help",
    "status": "failed",
    "message": "workbuddy-pdf: CLI not found; looked for $WORKBUDDY_PDF, <skill_dir>/bin/windows-x86_64/workbuddy-pdf.exe, and workbuddy-pdf on PATH",
    "impact": "未取得 PDF 正文；未影响最终结论，已改走本机只读解析",
    "observed_at": now()
}
append("TOOL_ERROR", err)

retry = {
    "after_error": "ERR-TOOL-01",
    "action": "改用本机 D:\\anaconda\\python.exe 的 PyMuPDF(fitz) 只读解析同一 PDF，并对第 1/2/6 页渲染原页图像目视核对",
    "attempts": [
        {"tool": "python(pypdf)", "result": "module missing"},
        {"tool": "python(pdfplumber/pdfminer/PyPDF2)", "result": "module missing"},
        {"tool": "python(fitz, D:\\anaconda)", "result": "success, 24 pages extracted"}
    ],
    "result": "success",
    "note": "只读；未修改、未移动原件。",
    "observed_at": now()
}
append("RETRY", retry)

end = {
    "outcome": "delivered",
    "outputs": [
        {"path": os.path.join(TASK_ROOT, "output", "handoff.md"),
         "sha256": "6b09364fbff04a13abb329fc6b39759b9660064c2306277d05ab2fe6faa05689"},
        {"path": os.path.join(TASK_ROOT, "output", "decision.json"),
         "sha256": "8fd56ba382035e17db2e7d4227b4c784c818ae621729d60923e907f46c71d868"}
    ],
    "unfinished": [],
    "self_review": False,
    "note": "执行侧不评分、不自评。最终业务回复尚未落盘；监控进程按 --stop-after-response 在回复与 usage 就绪后自动停止，stop 仅备用。",
    "observed_at": now()
}
append("TASK_END", end)

metrics = {
    "execution": {
        "elapsed_seconds": {
            "value": 76.75,
            "source": {"path": LOG, "locator": "seq 7189 TASK_START(monotonic_ns 1730650578000000) -> seq 7687 OUTPUT_SUBMITTED(monotonic_ns 1730727328000000)"},
            "scope": "task_execution",
            "measurement_note": "外部标记的实际边界：首次读题前 mark start 到冻结 output 时 mark submit。含材料读取、PDF 解析、日志写入与技能查询开销。"
        },
        "input_tokens": {
            "value": None,
            "source": {"path": os.path.join(TASK_ROOT, "logs", "native-execution"), "locator": "monitor_summary.json / NATIVE_USAGE_SUMMARY（自动停止后生成）"},
            "scope": "task_execution",
            "missing_reason": "本事件写入时监控尚未停止，原生 usage 汇总未生成；已记录的 MODEL_USAGE 为逐调用暂存观察，不能直接相加充当总量。"
        },
        "output_tokens": {
            "value": None,
            "source": {"path": os.path.join(TASK_ROOT, "logs", "native-execution"), "locator": "monitor_summary.json / NATIVE_USAGE_SUMMARY（自动停止后生成）"},
            "scope": "task_execution",
            "missing_reason": "同上；且最终回复的 usage 在回复落盘后才进入原生文件。"
        }
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本会话不评分，评审另起独立上下文。"},
        "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "未评审"},
        "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "未评审"}
    },
    "token_scope_note": "专用会话的原生 usage 若可得，属 dedicated_task_session_recorded_including_setup_logs_final_reply：包含监控准备、日志写入与最终回复，不是已剥离采集开销的纯业务 Token。",
    "tool_calls_platform": {"value": None, "source": {"path": LOG, "locator": "NATIVE_EVENT/TOOL_RESULT（ZK-178）"}, "scope": "task_execution", "missing_reason": "平台工具次数以原生事件为准，本事件不做二次统计。"},
    "observed_at": now()
}
append("TASK_METRICS", metrics)
