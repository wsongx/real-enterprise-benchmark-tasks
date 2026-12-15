import json, collections, sys

p = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\run.log"
rows = []
bad = 0
for i, line in enumerate(open(p, encoding="utf-8", errors="replace"), 1):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        bad += 1
        continue
    rows.append((i, d))

c = collections.Counter((d.get("task_id"), d.get("event")) for i, d in rows)
for k, v in sorted(c.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
    print(k, v)
print("total_json", len(rows), "bad_lines", bad)
