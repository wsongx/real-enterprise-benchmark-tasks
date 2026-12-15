import json
from pathlib import Path
p = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\input\materials\messages.json")
data = json.loads(p.read_text(encoding="utf-8"))
msgs = data['messages']
print('n=', len(msgs))
print('first keys', msgs[0].keys())
out = []
for m in msgs:
    content = m.get('content')
    text = ''
    if isinstance(content, str):
        text = content
    elif isinstance(content, dict):
        text = json.dumps(content, ensure_ascii=False)[:500]
    elif isinstance(content, list):
        text = json.dumps(content, ensure_ascii=False)[:500]
    out.append({
        'message_id': m.get('message_id') or m.get('id'),
        'sender_name': m.get('sender_name') or m.get('sender') or (m.get('from') or {}).get('name') if isinstance(m.get('from'), dict) else m.get('from'),
        'create_time': m.get('create_time') or m.get('created_at') or m.get('sent_at'),
        'edit_time': m.get('edit_time') or m.get('edited_at'),
        'text_preview': text[:400],
        'raw_keys': list(m.keys()),
    })
Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\logs\messages_summary.json").write_text(json.dumps({'chat': data.get('chat_name'), 'n': len(msgs), 'messages': out}, ensure_ascii=False, indent=2), encoding='utf-8')
print('done')