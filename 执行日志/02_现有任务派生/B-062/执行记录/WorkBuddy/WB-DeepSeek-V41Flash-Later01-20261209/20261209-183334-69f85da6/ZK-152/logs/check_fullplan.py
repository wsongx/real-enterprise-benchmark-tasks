import json, subprocess, sys, os

root = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6"
log = os.path.join(root, "run.log")
ids = []
for line in open(log, encoding="utf-8", errors="replace"):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("event") == "RUN_PLAN":
        data = d.get("data") or {}
        for key in ("planned_task_ids", "task_ids", "tasks", "plan"):
            v = data.get(key)
            if isinstance(v, list) and v and isinstance(v[0], str):
                ids = v
                break
        break
print("planned_count", len(ids))
if not ids:
    sys.exit("no plan found")

out = os.path.join(root, "ZK-152", "logs", "log_check-ZK-152-20261210T1406-fullplan.json")
cmd = [sys.executable, "-B", "-X", "utf8", r"D:\project\benchmark\tools\benchmark_runlog.py", "check",
       "--log", log, "--out", out]
for t in ids:
    cmd += ["--task-id", t]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("exit", r.returncode)
print("stdout_head", r.stdout[:300].replace("\n", " "))
print("stderr_head", r.stderr[:300].replace("\n", " "))
rep = json.load(open(out, encoding="utf-8"))
print("record_structure_valid", rep.get("record_structure_valid"))
print("core_valid", rep.get("core_record_structure_valid"))
print("envelope_errors", rep.get("envelope_errors"))
for t in rep.get("tasks", []):
    if t["task_id"] == "ZK-152":
        print("ZK-152 gaps", t.get("record_gaps"))
        print("ZK-152 coverage", {k: v["status"] for k, v in t["nine_section_coverage"].items()})
