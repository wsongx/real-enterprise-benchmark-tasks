import json
from pathlib import Path
p = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\input\materials\messages.json")
data = json.loads(p.read_text(encoding="utf-8"))
for m in data['messages']:
    sender = m.get('sender')
    text = m.get('text') or ''
    res = m.get('resources')
    print(m['message_id'], '|', sender, '|', (text or '')[:120].replace('\n',' '), '| res=', bool(res))