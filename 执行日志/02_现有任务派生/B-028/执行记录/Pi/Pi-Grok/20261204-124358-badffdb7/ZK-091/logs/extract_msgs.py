import json
from pathlib import Path

base = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-124358-badffdb7\ZK-091")
logs = base / "logs"
logs.mkdir(exist_ok=True)

for name in ["ZK-011-messages.json", "ZK-015-messages.json"]:
    with (base / "input" / "materials" / name).open(encoding="utf-8") as f:
        data = json.load(f)
    out = []
    out.append(f"chat_name={data.get('chat_name')}")
    out.append(f"timezone={data.get('timezone')}")
    out.append(f"snapshot_mode={data.get('snapshot_mode')}")
    out.append(f"n_messages={len(data['messages'])}")
    out.append("---")
    for m in data["messages"]:
        sender = m.get("sender") or {}
        text = (m.get("text") or "").replace("\r", "")
        out.append(
            f"MSG id={m.get('message_id')} pos={m.get('message_position')} "
            f"type={m.get('msg_type')} at={m.get('sent_at')} "
            f"sender={sender.get('display_name') or sender.get('name')} deleted={m.get('deleted')}"
        )
        if m.get("parent_id"):
            out.append(f"  parent={m.get('parent_id')} root={m.get('root_id')}")
        if text.strip():
            for line in text.split("\n"):
                out.append("  | " + line)
        for r in m.get("resources") or []:
            out.append(
                f"  RES type={r.get('type')} key={r.get('key')} "
                f"path={r.get('local_path')} ok={r.get('ok')} label={r.get('label')}"
            )
        out.append("")
    (logs / f"{name}.extract.txt").write_text("\n".join(out), encoding="utf-8")
    print(name, "messages", len(data["messages"]), "written")
