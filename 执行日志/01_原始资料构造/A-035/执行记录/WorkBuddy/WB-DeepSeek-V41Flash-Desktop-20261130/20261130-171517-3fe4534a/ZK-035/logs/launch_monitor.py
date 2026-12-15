import subprocess, sys, os, json

py = r"C:\Users\Admin\.workbuddypro\binaries\python\versions\3.13.12\python.exe"
tool = r"D:\project\benchmark\tools\workbuddy_monitor.py"
sf = r"C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-11-30-17-39-32\12421710-bac6-4e11-a3e4-c74ccec1debe.jsonl"
root = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a"
ev = os.path.join(root, "ZK-035", "logs", "native-execution")

args = [py, "-B", "-X", "utf8", tool, "watch",
        "--session-file", sf,
        "--session-id", "12421710-bac6-4e11-a3e4-c74ccec1debe",
        "--out", ev,
        "--log", os.path.join(root, "run.log"),
        "--run-id", "20261130-171517-3fe4534a",
        "--config-id", "WB-DeepSeek-V41Flash-Desktop-20261130",
        "--task-id", "ZK-035",
        "--phase", "execution",
        "--request-id", "01a22bd343e97814a233d74e76859326",
        "--dedicated-session",
        "--stop-after-response"]

DETACHED = 0x00000008
CREATE_NO_WINDOW = 0x08000000
CREATE_NEW_PROCESS_GROUP = 0x00000200

out = open(os.path.join(root, "ZK-035", "logs", "monitor.stdout.log"), "ab")
err = open(os.path.join(root, "ZK-035", "logs", "monitor.stderr.log"), "ab")

p = subprocess.Popen(args, stdout=out, stderr=err, stdin=subprocess.DEVNULL,
                     creationflags=DETACHED | CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP,
                     close_fds=True, cwd=root)
print(json.dumps({"pid": p.pid, "evidence": ev}))
