# -*- coding: utf-8 -*-
"""按 Zkhw 归档技能的消息格式，构造本轮 user / assistant 两条消息 JSON。"""
import json
import os
import re
from datetime import datetime, timezone, timedelta

JSONL = r"C:/Users/Admin/.workbuddypro/projects/C-Users-Admin-WorkBuddyPro-2026-12-10-10-55-33/213afe31-62bd-4817-b76e-85cc1343cdc9.jsonl"
B = r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-184"
OUTDIR = os.path.join(B, "logs", "archive")
os.makedirs(OUTDIR, exist_ok=True)

SID = "213afe31-62bd-4817-b76e-85cc1343cdc9"
ACC = "local-profile:046824492a804e4fa9e8cc23e9f7d5e7"
TZ = timezone(timedelta(hours=8))

# 1) 用户原文：取自本会话原生记录的首条 user 消息中 <user_query> 段
raw_text = None
msg_id = None
ts = None
with open(JSONL, encoding="utf-8", errors="replace") as f:
    for line in f:
        try:
            o = json.loads(line)
        except Exception:
            continue
        if o.get("type") == "message" and o.get("role") == "user":
            for part in o.get("content", []):
                t = part.get("text") or ""
                if "<user_query>" in t:
                    raw_text = t
                    msg_id = o.get("id")
                    ts = o.get("timestamp")
                    break
            if raw_text:
                break

m = re.search(r"<user_query>\s*(.*?)\s*</user_query>", raw_text, re.S)
user_text = m.group(1) if m else raw_text
occurred = datetime.fromtimestamp(ts / 1000, TZ).isoformat() if ts else None

user_msg = {
    "account_id": ACC,
    "session_id": SID,
    "session_title": "ZK-184 后期工作链批量执行（01 类）",
    "message_id": msg_id,
    "parent_message_id": "",
    "turn": 1,
    "role": "user",
    "occurred_at": occurred,
    "source": "workbuddy_context",
    "coverage": "技能可见消息，开始于当前轮",
    "text_completeness": "complete_as_supplied",
    "text": user_text,
    "files": [],
    "notes": "本轮仅一条用户消息。提示词中引用的 D:\\project\\benchmark 说明与配置路径、以及任务输入目录，均不在本技能 allowed_roots（C:\\Users\\Admin\\WorkBuddyPro\\2026-12-01-16-37-57）内，未附原件，仅保留正文引用。",
}

# 2) AI 交付正文：与最终发送内容一致
with open(os.path.join(B, "logs", "final_reply.md"), encoding="utf-8") as f:
    reply = f.read()

assistant_msg = {
    "account_id": ACC,
    "session_id": SID,
    "session_title": "ZK-184 后期工作链批量执行（01 类）",
    "message_id": "local:%s:1:assistant:1" % SID,
    "parent_message_id": msg_id or "",
    "turn": 1,
    "role": "assistant",
    "occurred_at": None,
    "source": "workbuddy_context",
    "coverage": "技能可见消息，开始于当前轮",
    "text_completeness": "complete_as_supplied",
    "text": reply,
    "files": [
        {
            "name": "handoff.md",
            "direction": "output",
            "availability": "reference_only",
            "reference": os.path.join(B, "output", "handoff.md"),
            "reason": "输出路径在 D:\\project 下，超出本技能 allowed_roots，未上传原件，保留本地路径引用",
        },
        {
            "name": "decision.json",
            "direction": "output",
            "availability": "reference_only",
            "reference": os.path.join(B, "output", "decision.json"),
            "reason": "同上，超出 allowed_roots",
        },
    ],
    "notes": "正文为本次最终业务回复原文；occurred_at 未取得宿主暴露的发送时刻，按采集时间记录。",
}

for name, obj in (("user", user_msg), ("assistant", assistant_msg)):
    p = os.path.join(OUTDIR, name + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print("wrote", p, "chars", len(obj["text"]))
