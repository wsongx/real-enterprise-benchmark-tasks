import json, os, subprocess, sys

ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a"
LOG = os.path.join(ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
DATADIR = os.path.join(ROOT, "ZK-013", "logs", "work", "logdata")
os.makedirs(DATADIR, exist_ok=True)

BASE = dict(run_id="20261130-171517-3fe4534a", agent="WorkBuddy",
            config_id="WB-DeepSeek-V41Flash-Desktop-20261130", task="ZK-013")


def append(event, phase, data, name=None):
    path = os.path.join(DATADIR, (name or event) + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", LOG,
           "--data", path, "--run-id", BASE["run_id"], "--agent", BASE["agent"],
           "--config-id", BASE["config_id"], "--phase", phase, "--event", event,
           "--task-id", BASE["task"]]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or r.stderr).strip()[:200])


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    for item in spec:
        append(item["event"], item["phase"], item["data"], item.get("name"))
