"""Hidden launcher for workbuddy_monitor.py watch (UTF-8 safe on Windows).

Reads launch_spec.json (UTF-8) from the same directory, spawns the monitor as a
detached, windowless child process, and prints its PID. The monitor keeps
running after this launcher exits so it can auto-stop on the bound response.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.environ.get("WBMON_SPEC") or os.path.join(HERE, "launch_spec.json")

with open(SPEC, "r", encoding="utf-8") as fh:
    spec = json.load(fh)

argv = [sys.executable, "-B", "-X", "utf8", spec["monitor_tool"], "watch"]
argv += spec["watch_args"]

stdout_path = spec["stdout_log"]
os.makedirs(os.path.dirname(stdout_path), exist_ok=True)
out = open(stdout_path, "ab", buffering=0)

DETACHED_PROCESS = 0x00000008
CREATE_NEW_PROCESS_GROUP = 0x00000200
CREATE_NO_WINDOW = 0x08000000

proc = subprocess.Popen(
    argv,
    stdin=subprocess.DEVNULL,
    stdout=out,
    stderr=subprocess.STDOUT,
    close_fds=True,
    cwd=spec.get("cwd") or None,
    creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP | CREATE_NO_WINDOW,
)
print("pid=%d" % proc.pid)
print("argv=" + json.dumps(argv, ensure_ascii=False))

if spec.get("probe_seconds"):
    import time
    time.sleep(float(spec["probe_seconds"]))
    rc = proc.poll()
    print("probe_rc=%r" % (rc,))
