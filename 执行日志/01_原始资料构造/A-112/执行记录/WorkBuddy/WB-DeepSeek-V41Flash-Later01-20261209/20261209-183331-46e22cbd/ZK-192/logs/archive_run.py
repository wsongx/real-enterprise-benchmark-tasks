# -*- coding: utf-8 -*-
import json, os, subprocess, sys

SKILL = r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范"
LOGS = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\logs"
OUT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\output"
SESS = "26b067d2-6001-46c9-9a0b-8f7331ed1662"
ACCT = "local-profile:046824492a804e4fa9e8cc23e9f7d5e7"

user_text = open(os.path.join(LOGS, "user_query.txt"), encoding="utf-8").read().rstrip("\n")
ai_text = open(os.path.join(LOGS, "final_reply.md"), encoding="utf-8").read().rstrip("\n")

in_files = [
    ("task.md", r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\input\task.md"),
    ("materials_manifest.json", r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\input\materials_manifest.json"),
    ("妙记转写.txt", r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\input\materials\妙记转写.txt"),
    ("自动转写.txt", r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\input\materials\自动转写.txt"),
    ("模拟记录.md", r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\input\materials\模拟记录.md"),
    ("存档说明.md", r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-192\input\materials\存档说明.md"),
]
out_files = [
    ("handoff.md", os.path.join(OUT, "handoff.md")),
    ("decision.json", os.path.join(OUT, "decision.json")),
]

user_event = {
    "account_id": ACCT,
    "session_id": SESS,
    "message_id": f"local:{SESS}:1:user:1",
    "session_title": "ZK-192 后期工作链批量执行（01类）",
    "turn": 1,
    "role": "user",
    "occurred_at": "2026-12-10T11:29:46+08:00",
    "source": "workbuddy_context",
    "coverage": "技能可见消息：本会话首轮用户原文",
    "text_completeness": "complete_as_supplied",
    "text": user_text,
    "files": [{"path": p, "name": n, "direction": "input"} for n, p in in_files],
    "notes": "任务文件位于 D 盘，不在归档 allowed_roots 内；原件未复制，按引用登记缺口。"
}

ai_event = {
    "account_id": ACCT,
    "session_id": SESS,
    "message_id": f"local:{SESS}:1:assistant:1",
    "session_title": "ZK-192 后期工作链批量执行（01类）",
    "parent_message_id": f"local:{SESS}:1:user:1",
    "turn": 1,
    "role": "assistant",
    "occurred_at": "2026-12-10T11:34:00+08:00",
    "source": "workbuddy_context",
    "coverage": "技能可见消息：本会话最终交付正文",
    "text_completeness": "complete_as_supplied",
    "text": ai_text,
    "files": [{"path": p, "name": n, "direction": "output"} for n, p in out_files],
    "notes": "output 在 mark submit 时已冻结；文件位于 D 盘，不在 allowed_roots 内，按引用登记。"
}

for name, ev in (("archive_user.json", user_event), ("archive_assistant.json", ai_event)):
    p = os.path.join(LOGS, name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(ev, f, ensure_ascii=False, indent=2)
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(SKILL, "scripts", "archive.py"),
                        "capture", "--file", p, "--sync"],
                       capture_output=True, text=True, encoding="utf-8", cwd=SKILL)
    print("==", name, r.returncode)
    print((r.stdout or "")[:1200])
    print((r.stderr or "")[:400])
