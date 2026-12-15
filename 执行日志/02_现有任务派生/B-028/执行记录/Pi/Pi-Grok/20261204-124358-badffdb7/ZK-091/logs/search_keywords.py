import json
import re
from pathlib import Path

base = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-124358-badffdb7\ZK-091")
keywords = ["12片", "3片", "9片", "5片", "放行", "下线", "批次", "实物", "入库", "后补", "盘", "晶圆", "部分交付", "部分产品"]
out = []
for name in ["ZK-011-messages.json", "ZK-015-messages.json"]:
    with (base / "input" / "materials" / name).open(encoding="utf-8") as f:
        data = json.load(f)
    out.append(f"===== {name} =====")
    for m in data["messages"]:
        text = m.get("text") or ""
        hits = [k for k in keywords if k in text]
        if hits:
            sender = (m.get("sender") or {}).get("display_name") or (m.get("sender") or {}).get("name")
            out.append(f"id={m.get('message_id')} at={m.get('sent_at')} sender={sender} hits={hits}")
            out.append(text[:500])
            out.append("---")
(base / "logs" / "keyword_hits.txt").write_text("\n".join(out), encoding="utf-8")
print("done", len(out))
