import json, os, subprocess, sys, datetime, hashlib

BASE = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-197"
SESSION = "f66f6327-367d-48e9-b4e1-7f0d0b3e6858"
ACCOUNT = "local-profile:046824492a804e4fa9e8cc23e9f7d5e7"

def rd(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

user_text = rd(os.path.join(BASE, "logs", "archive", "user.md"))
asst_text = rd(os.path.join(BASE, "logs", "archive", "assistant.md"))

inputs = [
    ("task.md", os.path.join(BASE, "input", "task.md")),
    ("初稿妙记.txt", os.path.join(BASE, "input", "materials", "初稿妙记.txt")),
    ("续录妙记.txt", os.path.join(BASE, "input", "materials", "续录妙记.txt")),
    ("模拟记录.md", os.path.join(BASE, "input", "materials", "模拟记录.md")),
    ("存档说明.md", os.path.join(BASE, "input", "materials", "存档说明.md")),
    ("出随货用的检验资料后续.mp4", os.path.join(BASE, "input", "materials", "出随货用的检验资料后续.mp4")),
]
outputs = [
    ("handoff.md", os.path.join(BASE, "output", "handoff.md")),
    ("decision.json", os.path.join(BASE, "output", "decision.json")),
]

ROOT_NOTE = ("文件路径不在本机归档配置 allowed_roots（仅 C:\\Users\\Admin\\WorkBuddyPro\\2026-12-01-16-37-57）内，"
             "且属评测题材料与产物，按范围限制只登记引用、不外传原件")

def files(lst, direction):
    out = []
    for name, path in lst:
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        out.append({
            "name": name,
            "direction": direction,
            "availability": "reference_only",
            "reference": path,
            "sha256": sha,
            "reason": ROOT_NOTE,
        })
    return out

now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")

COMMON = {
    "account_id": ACCOUNT,
    "session_id": SESSION,
    "session_title": "ZK-197 审核回复后继续打印但不解释前面的差额",
    "source": "workbuddy_context",
    "coverage": "技能可见消息，开始于当前轮（本会话首轮）",
}
MSGS = [
        {
            "message_id": f"local:{SESSION}:1:user:1",
            "turn": 1,
            "role": "user",
            "occurred_at": "2026-12-10T14:26:03+08:00",
            "text_completeness": "complete_as_supplied",
            "text": user_text,
            "files": files(inputs, "input"),
            "notes": "用户指令原文；文件为本题 input，按范围限制登记引用",
        },
        {
            "message_id": f"local:{SESSION}:1:assistant:2",
            "parent_message_id": f"local:{SESSION}:1:user:1",
            "turn": 1,
            "role": "assistant",
            "occurred_at": now,
            "text_completeness": "complete_as_supplied",
            "text": asst_text,
            "files": files(outputs, "output"),
            "notes": "本轮交付正文（与最终回复同文）；产物按范围限制登记引用",
        },
]

for i, m in enumerate(MSGS, 1):
    d = dict(COMMON)
    d.update(m)
    p = os.path.join(BASE, "logs", "archive", f"event_{i}_{m['role']}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print("wrote", p)
