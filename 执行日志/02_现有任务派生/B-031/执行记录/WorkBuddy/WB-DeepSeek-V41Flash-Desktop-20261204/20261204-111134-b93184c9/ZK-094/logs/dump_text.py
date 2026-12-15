import json, sys

path = sys.argv[1]
with open(path, encoding='utf-8') as f:
    data = json.load(f)
if isinstance(data, dict):
    for k, v in data.items():
        if isinstance(v, list):
            data = v
            break

for m in data:
    mid = m.get('message_id')
    pos = m.get('message_position')
    t = m.get('sent_at')
    name = (m.get('sender') or {}).get('name')
    text = (m.get('text') or '').replace('\n', ' | ')
    print(f"[{pos}] {mid} {t} {name}: {text}")
    print('-' * 100)
