# -*- coding: utf-8 -*-
"""Append declared run-log events for ZK-104 in order (same locked writer)."""
import json, os, subprocess, sys

RUN_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-111338-4e63f153"
LOG = os.path.join(RUN_ROOT, "run.log")
DATA_DIR = os.path.join(RUN_ROOT, "ZK-104", "logs", "_logdata")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261204-111338-4e63f153"
CONFIG_ID = "WB-DeepSeek-V41Flash-Desktop-20261204"

EVENTS = json.load(open(sys.argv[1], encoding="utf-8"))

os.makedirs(DATA_DIR, exist_ok=True)
for i, ev in enumerate(EVENTS):
    path = os.path.join(DATA_DIR, "%02d_%s.json" % (i + 1, ev["event"].lower()))
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(ev["data"], fh, ensure_ascii=False, indent=2)
    cmd = [r"D:\anaconda\python.exe", "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", path, "--run-id", RUN_ID, "--agent", "WorkBuddy",
           "--config-id", CONFIG_ID, "--phase", ev.get("phase", "execution"),
           "--event", ev["event"]]
    if ev.get("task_id"):
        cmd += ["--task-id", ev["task_id"]]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(ev["event"], out.returncode, (out.stdout or "").strip()[:120], (out.stderr or "").strip()[:200])
