import json
from pathlib import Path
p = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\input\materials\messages.json")
data = json.loads(p.read_text(encoding="utf-8"))
print(type(data), len(data) if hasattr(data,'__len__') else '')
if isinstance(data, list):
    for m in data:
        mid = m.get('message_id') or m.get('id') or m.get('om_id')
        keys = list(m.keys())[:20]
        print('KEYS sample', keys)
        break
    out = []
    for m in data:
        out.append({
            'id': m.get('message_id') or m.get('id'),
            'sender': m.get('sender') or m.get('from') or m.get('sender_name'),
            'time': m.get('create_time') or m.get('sent_at') or m.get('time'),
            'text': (m.get('text') or m.get('content') or m.get('body') or '')[:200] if isinstance(m.get('text') or m.get('content') or m.get('body') or '', str) else str(m.get('content'))[:300],
            'has_file': bool(m.get('files') or m.get('attachments') or m.get('file')),
        })
    Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\logs\messages_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
    print('count', len(out))
elif isinstance(data, dict):
    print(data.keys())
    Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\logs\messages_keys.json").write_text(json.dumps({k: type(v).__name__ for k,v in data.items()}, ensure_ascii=False, indent=2), encoding='utf-8')