import json
from datetime import datetime

p = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\run.log"
for line in open(p, encoding="utf-8", errors="replace"):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("task_id") == "ZK-152" and d.get("event") in ("TASK_START", "OUTPUT_SUBMITTED"):
        print(d.get("seq"), d.get("event"), d.get("logged_at"))
        print("   ", json.dumps(d.get("data"), ensure_ascii=False)[:600])
