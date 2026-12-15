# -*- coding: utf-8 -*-
import json

base = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-120631-372892a2\ZK-086\input\materials"
out = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-120631-372892a2\ZK-086\logs\zk002_all.txt"

data = json.load(open(f"{base}/ZK-002-messages.json", encoding="utf-8"))
with open(out, "w", encoding="utf-8") as o:
    o.write(f"chat={data.get('chat_name')} start={data.get('start')} cutoff={data.get('cutoff')}\n")
    for m in data["messages"]:
        mid = m.get("message_id")
        sender = m.get("sender")
        text = m.get("text") or ""
        o.write(f"\n--- {mid} | {sender} | edited={m.get('edited_at')} deleted={m.get('deleted')}\n")
        o.write(text + "\n")
        if m.get("resources"):
            o.write("resources=" + json.dumps(m["resources"], ensure_ascii=False)[:500] + "\n")

# also dump ZK-020 texts briefly
out2 = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-120631-372892a2\ZK-086\logs\zk020_all.txt"
data2 = json.load(open(f"{base}/ZK-020-messages.json", encoding="utf-8"))
with open(out2, "w", encoding="utf-8") as o:
    for m in data2["messages"]:
        mid = m.get("message_id")
        sender = m.get("sender")
        name = sender.get("name") if isinstance(sender, dict) else sender
        text = m.get("text") or ""
        o.write(f"\n--- {mid} | {name}\n{text}\n")

print("done")
