# -*- coding: utf-8 -*-
import json

base = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-120631-372892a2\ZK-086\input\materials"
out = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-120631-372892a2\ZK-086\logs\msg_hits.txt"
keys = [
    "库管",
    "出库",
    "台账",
    "ERP",
    "WAREHOUSE",
    "发货",
    "线下",
    "移库",
    "领料",
    "S-0050",
    "S-0027",
    "S-0073",
    "裂片",
    "中测",
    "截图",
    "回归",
    "线上",
]


def text_of(m):
    parts = []
    for k in ["text", "content", "body", "message", "msg", "plain_text"]:
        v = m.get(k)
        if isinstance(v, str):
            parts.append(v)
        elif isinstance(v, (dict, list)):
            parts.append(json.dumps(v, ensure_ascii=False))
    for k in ["content_list", "elements", "rich_text", "blocks"]:
        if k in m:
            parts.append(json.dumps(m[k], ensure_ascii=False))
    if not parts:
        parts.append(json.dumps(m, ensure_ascii=False)[:3000])
    return "\n".join(parts)


with open(out, "w", encoding="utf-8") as o:
    for fname in ["ZK-002-messages.json", "ZK-020-messages.json"]:
        data = json.load(open(f"{base}/{fname}", encoding="utf-8"))
        o.write(f"\n===== {fname} chat={data.get('chat_name')} =====\n")
        o.write("msg0_keys=" + str(list(data["messages"][0].keys())) + "\n")
        for m in data["messages"]:
            t = text_of(m)
            hits = [k for k in keys if k in t]
            if not hits:
                continue
            mid = m.get("message_id") or m.get("id") or m.get("msg_id")
            sender = (
                m.get("sender_name")
                or m.get("sender")
                or m.get("from")
                or m.get("user")
                or m.get("author")
            )
            ts = m.get("timestamp") or m.get("create_time") or m.get("time")
            o.write(f"--- mid={mid} sender={sender} ts={ts} hits={hits}\n")
            o.write(t[:3000].replace("\r", "") + "\n\n")

print("written", out)
