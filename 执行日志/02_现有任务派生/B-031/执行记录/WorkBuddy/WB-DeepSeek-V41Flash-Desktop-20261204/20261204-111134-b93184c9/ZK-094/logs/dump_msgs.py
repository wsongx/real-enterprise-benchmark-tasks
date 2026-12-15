import json, sys

path = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
with open(path, encoding='utf-8') as f:
    data = json.load(f)

if isinstance(data, dict):
    for k, v in data.items():
        if isinstance(v, list):
            data = v
            break

print("count", len(data))
print("keys of first:", list(data[0].keys()) if data else None)
for i, m in enumerate(data[:limit]):
    print("=" * 60)
    print(i, json.dumps(m, ensure_ascii=False)[:1200])
