import json

p = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\run.log"
checks = {}
for line in open(p, encoding="utf-8", errors="replace"):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("task_id") == "ZK-152" and d.get("seq") in (3399, 3407, 3521, 3522):
        checks[d["seq"]] = d

te = checks.get(3521, {})
role = te.get("data", {}).get("artifacts", [{}])[0].get("role", "")
print("seq3521 role_ok:", role.startswith("交接说明"), "| has_replacement_char:", "\ufffd" in role)
tm = checks.get(3522, {})
note = tm.get("data", {}).get("measurement_note", "")
print("seq3522 note_ok:", "首次读题" in note, "| has_replacement_char:", "\ufffd" in note)
cl = checks.get(3399, {})
print("seq3399 finding_ok:", "首次创建" in cl.get("data", {}).get("prior_attempt_check", {}).get("finding", ""))
mr = checks.get(3407, {})
kc = mr.get("data", {}).get("key_conclusion", "")
print("seq3407 conclusion:", kc)
print("replacement_total:", sum(1 for s in [role, note, kc] if "\ufffd" in s))
