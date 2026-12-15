import json, hashlib, os
run = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-111404-6a2169f0'
base = os.path.join(run, 'ZK-108')
d = json.load(open(os.path.join(base, 'output', 'decision.json'), encoding='utf-8'))
print('decision ok:', d)
def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()
rels = [
    'input/task.md',
    'input/materials/模拟记录.md',
    'input/materials/transcript-visible.txt',
    'input/materials_manifest.json',
    'input/materials/episode-000-190.mp4',
    'input/materials/frame-090.png',
    'output/handoff.md',
    'output/decision.json',
]
for rel in rels:
    print(rel, h(os.path.join(base, rel.replace('/', os.sep))))
