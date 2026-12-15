import re, zlib, sys

path = sys.argv[1]
d = open(path, 'rb').read()

top_objs = {}
top_streams = {}
for m in re.finditer(rb'(?<![0-9])(\d+)\s+0\s+obj\b', d):
    onum = int(m.group(1))
    e = d.find(b'endobj', m.end())
    if e < 0:
        continue
    body = d[m.end():e]
    top_objs[onum] = body
    sm = re.search(rb'stream\r?\n', body)
    if sm:
        raw = body[sm.end():]
        raw = raw[:raw.find(b'endstream')] if b'endstream' in raw else raw
        try:
            top_streams[onum] = zlib.decompress(raw)
        except Exception:
            top_streams[onum] = raw

objs = dict(top_objs)
for onum, s in top_streams.items():
    m = re.match(rb'\s*((?:\d+\s+\d+\s+)+)', s)
    if not m:
        continue
    first = m.end()
    nums = [(int(a), int(b)) for a, b in re.findall(rb'(\d+)\s+(\d+)', s[:first])]
    if not nums:
        continue
    offs = [o for _, o in nums]
    if any(offs[i] > offs[i + 1] for i in range(len(offs) - 1)) or first + offs[-1] > len(s):
        continue
    for i, (on, off) in enumerate(nums):
        end = first + (nums[i + 1][1] if i + 1 < len(nums) else len(s) - first)
        if on not in objs:
            objs[on] = s[first + off:end]

def parse_cmap(data):
    mp = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', data, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            mp[int(a, 16)] = bytes.fromhex(b.decode()).decode('utf-16-be', 'ignore')
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', data, re.S):
        for a, b, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            lo, hi, st = int(a, 16), int(b, 16), int(c, 16)
            for k in range(lo, hi + 1):
                mp[k] = chr(st + (k - lo))
    return mp

cmaps = {}
for onum, body in objs.items():
    if b'/Type0' in body:
        m = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', body)
        if m:
            data = top_streams.get(int(m.group(1))) or objs.get(int(m.group(1)))
            if data and (b'beginbfchar' in data or b'beginbfrange' in data):
                cmaps[onum] = parse_cmap(data)

name2obj = {}
for r in re.findall(rb'/Font\s*<<([^>]*)>>', d):
    for nm, on in re.findall(rb'/(\w+)\s+(\d+)\s+0\s+R', r):
        name2obj[nm.decode()] = int(on)

def dec_hex(h, fo):
    mp = cmaps.get(fo, {})
    return ''.join(mp.get(int(h[i:i + 4], 16), '\ufffd') for i in range(0, len(h) - 3, 4))

content_streams = [s for s in top_streams.values() if b' Tf' in s and b'BT' in s]
content_streams.sort(key=lambda s: s.count(b'Tj'), reverse=True)

TOKEN = re.compile(r'/(\w+)\s+([\d.]+)\s+Tf|([\d.\-]+)\s+([\d.\-]+)\s+Td|\[((?:[^\[\]\\]|\\.)*)\]\s*TJ|<([0-9A-Fa-f]+)>\s*Tj|\(((?:[^()\\]|\\.)*)\)\s*Tj')

for pi, cs in enumerate(content_streams, 1):
    txt = cs.decode('latin-1')
    cur = None
    x = y = 0.0
    items = []
    for m in TOKEN.finditer(txt):
        if m.group(1):
            cur = name2obj.get(m.group(1))
        elif m.group(3) is not None:
            x, y = float(m.group(3)), float(m.group(4))
        elif m.group(5) is not None:
            buf = ''.join(dec_hex(h, cur) for h in re.findall(r'<([0-9A-Fa-f]+)>', m.group(5)))
            plain = ''.join(re.findall(r'\((?:[^()\\]|\\.)*\)', m.group(5)))
            plain = plain.replace('(', '').replace(')', '')
            if buf or plain:
                items.append((round(y, 1), round(x, 1), buf + plain))
        elif m.group(6) is not None:
            items.append((round(y, 1), round(x, 1), dec_hex(m.group(6), cur)))
        elif m.group(7) is not None:
            items.append((round(y, 1), round(x, 1), m.group(7)))
    print('=' * 22, f'PAGE-CONTENT {pi} (items {len(items)})', '=' * 22)
    lines = {}
    for yy, xx, t in items:
        lines.setdefault(yy, []).append((xx, t))
    for yy in sorted(lines, reverse=True):
        print(f'[y={yy:6.1f}] ' + ''.join(t for _, t in sorted(lines[yy])))
