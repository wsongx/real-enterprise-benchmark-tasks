import json, os

p = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\run.log"
want = {"ZK-152", "ZK-153", "ZK-155"}
for i, line in enumerate(open(p, encoding="utf-8", errors="replace"), 1):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("task_id") in want and d.get("event") in (
        "CONFIG_SNAPSHOT", "INPUT_SNAPSHOT", "TASK_START", "MONITOR_START",
        "CLAIM_RECORDED", "AUTO_STOP_ENABLED",
    ):
        data = d.get("data") or {}
        brief = {k: data.get(k) for k in list(data)[:6]}
        print(i, d.get("task_id"), d.get("event"), d.get("logged_at"), d.get("record_source"), json.dumps(brief, ensure_ascii=False)[:220])

print("--- dirs ---")
root = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6"
for t in ["ZK-152", "ZK-153", "ZK-155"]:
    d = os.path.join(root, t)
    if os.path.isdir(d):
        print(t, "EXISTS", "created", __import__("datetime").datetime.fromtimestamp(os.path.getctime(d)).isoformat())
        for f in sorted(os.listdir(d)):
            fp = os.path.join(d, f)
            print("   ", f, "mtime", __import__("datetime").datetime.fromtimestamp(os.path.getmtime(fp)).isoformat())
    else:
        print(t, "MISSING")
