import re, zlib, sys, json

path = sys.argv[1]
d = open(path, 'rb').read()

# --- top-level objects ---
objs = {}
for m in re.finditer(rb'(\d+)\s+0\s+obj\b(.*?)\bendobj', d, re.S):
    objs[int(m.group(1))] = m.group(2)

# --- object streams ---
def find_streams(buf):
    out = []
    for m in re.finditer(rb'stream\r?\n', buf):
        st = m.end()
        e = buf.find(b'endstream', st)
        if e < 0:
            continue
        raw = buf[st:e]
        try:
            out.append(zlib.decompress(raw))
        except Exception:
            pass
    return out

streams = find_streams(d)

for s in streams:
    if b'/ObjStm' in s[:400] or (b'/N ' in s[:400] and b'/First' in s[:400]):
        pass

# detect objstm by structure: header numbers then objects
for s in streams:
    head = s[:200]
    if not re.match(rb'^\s*\d+\s+\d+', head):
        continue
    # try parse as objstm: first two ints N, First
    m = re.match(rb'\s*(\d+)\s+(\d+)', s)
    if not m:
        continue
    n, first = int(m.group(1)), int(m.group(2))
    if n <= 0 or n > 2000 or first <= 0 or first > len(s):
        continue
    # header pairs
    pairs = re.findall(rb'(\d+)\s+(\d+)', s[:first])
    if len(pairs) < n:
        continue
    try:
        nums = [(int(a), int(b)) for a, b in pairs[:n]]
    except Exception:
        continue
    # sanity: offsets increasing
    offs = [o for _, o in nums]
    if any(offs[i] > offs[i+1] for i in range(len(offs)-1)):
        continue
    for i, (onum, off) in enumerate(nums):
        end = first + (nums[i+1][1] if i+1 < len(nums) else len(s)-first)
        body = s[first+off:end]
        if onum not in objs:
            objs[onum] = body

# --- build cid->unicode maps per ToUnicode stream object ---
def parse_cmap(data):
    mp = {}
    txt = data
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            cid = int(a, 16)
            u = bytes.fromhex(b.decode()).decode('utf-16-be', 'ignore')
            mp[cid] = u
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        body = m.group(1)
        for a, b, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', body):
            lo, hi, st = int(a, 16), int(b, 16), int(c, 16)
            for k in range(lo, hi+1):
                try:
                    mp[k] = chr(st + (k-lo))
                except Exception:
                    pass
    return mp

# map stream object -> decoded content (for ToUnicode streams referenced by object number)
stream_by_obj = {}
for m in re.finditer(rb'(\d+)\s+0\s+obj\b(.*?)\bendobj', d, re.S):
    onum = int(m.group(1))
    body = m.group(2)
    sm = re.search(rb'stream\r?\n(.*)$', body, re.S)
    if not sm:
        continue
    raw = sm.group(1)
    e = raw.find(b'endstream')
    if e >= 0:
        raw = raw[:e]
    try:
        stream_by_obj[onum] = zlib.decompress(raw)
    except Exception:
        stream_by_obj[onum] = raw

cmaps = {}
for onum, body in objs.items():
    if b'/Type0' in body or b'/TrueType' in body or b'/Type1' in body:
        m = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', body)
        if m:
            ref = int(m.group(1))
            if ref in stream_by_obj:
                cmaps[onum] = parse_cmap(stream_by_obj[ref])

if '--dump' in sys.argv:
    print(json.dumps({str(k): v for k, v in objs.items() if k in (41,42,43,44,668,671,674)}, ensure_ascii=False)[:3000])
    print('cmaps for', sorted(cmaps), {k: len(v) for k, v in cmaps.items()})
    sys.exit(0)

# --- extract text from content streams ---
fontmap = {b'C2_0': 668, b'C2_1': 41, b'C2_2': 42, b'C2_3': 43, b'TT0': 671, b'TT1': 44, b'TT2': 674}

def decode_hex(h, fontobj):
    mp = cmaps.get(fontobj, {})
    out = []
    for i in range(0, len(h)-1, 4):
        cid = int(h[i:i+4], 16)
        out.append(mp.get(cid, '\ufffd'))
    return ''.join(out)

# content streams: the ones containing 'Tf'
content_streams = [s for s in streams if b' Tf' in s and b'BT' in s]

pages = []
for cs in content_streams:
    txt = cs.decode('latin-1')
    cur_font = None
    items = []  # (x, y, text)
    x = y = 0.0
    for m in re.finditer(r'/(\w+)\s+[\d.]+\s+Tf|([\d.\-]+)\s+([\d.\-]+)\s+Td|<([0-9A-Fa-f]+)>\s*Tj|\(((?:[^()\\]|\\.)*)\)\s*Tj|\[(.*?)\]\s*TJ', txt):
        if m.group(1):
            cur_font = fontmap.get(m.group(1).encode())
        elif m.group(2) is not None:
            x = float(m.group(2)); y = float(m.group(3))
        elif m.group(4) is not None:
            items.append((round(y, 1), round(x, 1), decode_hex(m.group(4), cur_font)))
        elif m.group(5) is not None:
            s = m.group(5).replace('\\(', '(').replace('\\)', ')').replace('\\\\', '\\')
            items.append((round(y, 1), round(x, 1), s))
        elif m.group(6) is not None:
            parts = re.findall(r'<([0-9A-Fa-f]+)>|\((?:[^()\\]|\\.)*\)', m.group(6))
            buf = ''
            for p in re.findall(r'<([0-9A-Fa-f]+)>', m.group(6)):
                buf += decode_hex(p, cur_font)
            if buf:
                items.append((round(y, 1), round(x, 1), buf))
    pages.append(items)

for pi, items in enumerate(pages, 1):
    print('=' * 20, 'PAGE', pi, '=' * 20)
    # group by y descending
    lines = {}
    for y, x, t in items:
        lines.setdefault(y, []).append((x, t))
    for y in sorted(lines, reverse=True):
        segs = sorted(lines[y])
        print(f'[y={y}] ' + ''.join(t for _, t in segs))
