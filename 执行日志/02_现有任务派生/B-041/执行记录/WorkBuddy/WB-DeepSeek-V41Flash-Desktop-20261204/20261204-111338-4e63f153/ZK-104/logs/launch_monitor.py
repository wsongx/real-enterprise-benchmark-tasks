import subprocess, sys, os
run_root = r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111338-4e63f153"
evidence = os.path.join(run_root, "ZK-104", "logs", "native-execution")
stdout = open(os.path.join(run_root, "ZK-104", "logs", "monitor.stdout.log"), "ab")
stderr = open(os.path.join(run_root, "ZK-104", "logs", "monitor.stderr.log"), "ab")
cmd = [
    r"D:/anaconda/python.exe", "-B", "-X", "utf8",
    r"D:/project/benchmark/tools/workbuddy_monitor.py", "watch",
    "--session-file", r"C:/Users/Admin/.workbuddypro/projects/c-Users-Admin-WorkBuddyPro-2026-12-04-11-12-33/33df16e6-9ede-4914-8420-3b9f4a2b58fe.jsonl",
    "--session-id", "33df16e6-9ede-4914-8420-3b9f4a2b58fe",
    "--out", evidence,
    "--log", os.path.join(run_root, "run.log"),
    "--run-id", "20261204-111338-4e63f153",
    "--config-id", "WB-DeepSeek-V41Flash-Desktop-20261204",
    "--task-id", "ZK-104",
    "--phase", "execution",
    "--request-id", "01a23f0a1cd77840b588cf77f302bf75",
    "--dedicated-session",
    "--stop-after-response",
]
DETACHED_PROCESS = 0x00000008
CREATE_NEW_PROCESS_GROUP = 0x00000200
p = subprocess.Popen(cmd, stdout=stdout, stderr=stderr, stdin=subprocess.DEVNULL,
                     creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP, close_fds=True)
print("pid", p.pid)
