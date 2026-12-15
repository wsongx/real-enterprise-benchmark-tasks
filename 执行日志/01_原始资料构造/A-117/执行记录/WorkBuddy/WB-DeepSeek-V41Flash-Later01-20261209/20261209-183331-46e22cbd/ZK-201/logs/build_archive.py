import io, json, os, re, datetime

SESS = "65adae5d-3f29-4c00-ab8b-a721ad6385f1"
SRC = r"C:\Users\Admin\.workbuddypro\projects\C-Users-Admin-WorkBuddyPro-2026-12-10-11-47-20\65adae5d-3f29-4c00-ab8b-a721ad6385f1.jsonl"
TASK = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-201"
REPLY = os.path.join(TASK, "logs", "final-reply.md")
OUT = os.path.join(TASK, "logs", "archive-events.json")

user_text = None
with io.open(SRC, encoding="utf-8") as fh:
    for ln in fh:
        ln = ln.strip()
        if not ln:
            continue
        try:
            o = json.loads(ln)
        except Exception:
            continue
        if o.get("role") == "user" and o.get("type") == "message":
            parts = o.get("content") or []
            buf = "".join(p.get("text", "") for p in parts if isinstance(p, dict))
            m = re.search(r"<user_query>(.*?)</user_query>", buf, re.S)
            if m:
                user_text = m.group(1).strip()
                break

if user_text is None:
    raise SystemExit("user_query not found")

reply = io.open(REPLY, encoding="utf-8").read()

inp = os.path.join(TASK, "input")
mat = os.path.join(inp, "materials")
in_files = [
    {"path": os.path.join(inp, "task.md"), "name": "task.md", "direction": "input"},
    {"path": os.path.join(inp, "materials_manifest.json"), "name": "materials_manifest.json", "direction": "input"},
    {"path": os.path.join(mat, "周会2026.07.05妙记.txt"), "name": "周会2026.07.05妙记.txt", "direction": "input"},
    {"path": os.path.join(mat, "模拟记录.md"), "name": "模拟记录.md", "direction": "input"},
    {"path": os.path.join(mat, "存档说明.md"), "name": "存档说明.md", "direction": "input"},
]
out_files = [
    {"path": os.path.join(TASK, "output", "handoff.md"), "name": "handoff.md", "direction": "output"},
    {"path": os.path.join(TASK, "output", "decision.json"), "name": "decision.json", "direction": "output"},
]

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()

events = [
    {
        "account_id": "local-profile:046824492a804e4fa9e8cc23e9f7d5e7",
        "session_id": SESS,
        "message_id": "local:%s:1:user:1" % SESS,
        "session_title": "ZK-201 净化间复验通过还没决定按阜新执行（基准评测执行会话）",
        "parent_message_id": None,
        "turn": 1,
        "role": "user",
        "occurred_at": now,
        "source": "workbuddy_context",
        "coverage": "技能可见消息，开始于当前轮",
        "text_completeness": "complete_as_supplied",
        "text": user_text,
        "files": in_files,
        "notes": "平台未暴露逐条消息 ID，使用本任务稳定 local 关联 ID；会话 ID 取宿主 CODEBUDDY_SESSION_ID；文本取自原生 JSONL 中 user_query 段，未改写"
    },
    {
        "account_id": "local-profile:046824492a804e4fa9e8cc23e9f7d5e7",
        "session_id": SESS,
        "message_id": "local:%s:1:assistant:1" % SESS,
        "session_title": "ZK-201 净化间复验通过还没决定按阜新执行（基准评测执行会话）",
        "parent_message_id": "local:%s:1:user:1" % SESS,
        "turn": 1,
        "role": "assistant",
        "occurred_at": now,
        "source": "workbuddy_context",
        "coverage": "技能可见消息，开始于当前轮",
        "text_completeness": "complete_as_supplied",
        "text": reply,
        "files": out_files,
        "notes": "AI 交付正文，与最终发送回复一致；附本题两个输出产物"
    },
]

with io.open(OUT, "w", encoding="utf-8") as fh:
    json.dump(events, fh, ensure_ascii=False, indent=1)

print("events", len(events), "user_chars", len(user_text), "reply_chars", len(reply))
print("out", OUT)
