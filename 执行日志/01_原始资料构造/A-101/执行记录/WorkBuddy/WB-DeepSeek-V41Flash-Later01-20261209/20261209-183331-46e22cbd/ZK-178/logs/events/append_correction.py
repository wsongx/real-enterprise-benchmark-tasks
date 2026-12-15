import json, os, subprocess, sys
from datetime import datetime, timezone, timedelta

TASK_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-178"
LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\run.log"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
EVT_DIR = os.path.join(TASK_ROOT, "logs", "events")
CST = timezone(timedelta(hours=8))

data = {
    "corrects_seq": 6970,
    "field": "conditions.host_version",
    "registered_value": "5.11.0.1755",
    "observed_value": "5.12.0.4016",
    "evidence": ["env: WORKBUDDY_APP_VERSION=5.12.0.4016", "env: CODEBUDDY_CUSTOM_HEADERS=X-Client-Version: 5.12.0.4016"],
    "impact": "登记配置与本次实际宿主版本不一致；模型与工具面未变（CODEBUDDY_CURRENT_MODEL_ID=deepseek-v4.1-flash）。同轮 conditions_sha256 仍按登记值计算，跨轮条件比对时须另行说明此差异。",
    "action_taken": "按用户指令保持现有设置继续本题；未修改 config.json，未新开轮次（重测须用户另行授权）。",
    "observed_at": datetime.now(CST).isoformat()
}
p = os.path.join(EVT_DIR, "CORRECTION.json")
with open(p, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", LOG, "--data", p,
       "--run-id", "20261209-183331-46e22cbd", "--agent", "WorkBuddy",
       "--config-id", "WB-DeepSeek-V41Flash-Later01-20261209", "--phase", "setup",
       "--event", "CORRECTION", "--task-id", "ZK-178"]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print((r.stdout or "").strip()[:160], (r.stderr or "").strip()[:200])
