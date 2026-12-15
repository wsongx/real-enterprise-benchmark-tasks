import re, zlib, sys

path, outp = sys.argv[1], sys.argv[2]
data = open(path, 'rb').read()

objs = {}
for m in re.finditer(rb'(?<![0-9])(\d+)\s+(\d+)\s+obj\b', data):
    num = int(m.group(1)); start = m.end()
    e = data.find(b'endobj', start)
    if e == -1: continue
    objs[num] = data[start:e]

def decomp(body):
    i = body.find(b'stream')
    if i == -1: return None
    j = i + 6
    while j < len(body) and body[j:j+1] in (b'\r', b'\n'): j += 1
    k = body.rfind(b'endstream')
    raw = body[j:k] if k != -1 else body[j:]
    if b'FlateDecode' in body[:i]:
        try: return zlib.decompress(raw)
        except Exception:
            try: return zlib.decompressobj().decompress(raw)
            except Exception: return None
    return raw

for num, body in list(objs.items()):
    if b'/ObjStm' in body[:500]:
        s = decomp(body)
        if not s: continue
        mN = re.search(rb'/N\s+(\d+)', body); mF = re.search(rb'/First\s+(\d+)', body)
        if not (mN and mF): continue
        N, first = int(mN.group(1)), int(mF.group(1))
        head = s[:first].split()
        pairs = [(int(head[i]), int(head[i+1])) for i in range(0, 2*N, 2)]
        for idx, (onum, off) in enumerate(pairs):
            end = pairs[idx+1][1] + first if idx+1 < len(pairs) else len(s)
            if onum not in objs: objs[onum] = s[first+off:end]

def brace(body, key):
    i = body.find(key)
    if i == -1: return None
    j = body.find(b'<<', i)
    if j == -1 or j - i > 60: return None
    depth, k = 0, j
    while k < len(body) - 1:
        if body[k:k+2] == b'<<': depth += 1; k += 2; continue
        if body[k:k+2] == b'>>':
            depth -= 1; k += 2
            if depth == 0: return body[j:k]
            continue
        k += 1
    return None

def deref(t):
    if t is None: return b''
    m = re.match(rb'\s*(\d+)\s+\d+\s+R\s*$', t)
    return objs.get(int(m.group(1)), b'') if m else t

def parse_cmap(s):
    cm = {}
    for blk in re.findall(rb'beginbfchar(.*?)endbfchar', s, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            try: cm[int(a, 16)] = bytes.fromhex(b.decode()).decode('utf-16-be', 'ignore')
            except Exception: pass
    for blk in re.findall(rb'beginbfrange(.*?)endbfrange', s, re.S):
        for a, b, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo, hi, base = int(a, 16), int(b, 16), int(c, 16)
            for i in range(min(hi - lo + 1, 4096)):
                try: cm[lo + i] = chr(base + i)
                except Exception: pass
        for a, b, arr in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]', blk, re.S):
            lo = int(a, 16)
            for i, it in enumerate(re.findall(rb'<([0-9A-Fa-f]+)>', arr)):
                try: cm[lo + i] = bytes.fromhex(it.decode()).decode('utf-16-be', 'ignore')
                except Exception: pass
    return cm

def kids(n, acc):
    b = objs.get(n, b'')
    if re.search(rb'/Type\s*/Page[^s]', b): acc.append(n); return
    kd = brace(b, b'/Kids')
    if kd:
        for r in re.findall(rb'(\d+)\s+\d+\s+R', kd): kids(int(r), acc)

order = []
for num, b in objs.items():
    if re.search(rb'/Type\s*/Catalog', b):
        pg = re.search(rb'/Pages\s+(\d+)\s+\d+\s+R', b)
        if pg: kids(int(pg.group(1)), order)
if not order:
    order = [n for n, b in objs.items() if re.search(rb'/Type\s*/Page[^s]', b)]

def page_fonts(pb):
    res = brace(pb, b'/Resources')
    if res is None:
        m = re.search(rb'/Resources\s+(\d+)\s+\d+\s+R', pb); res = deref(m.group(1)) if m else b''
    fd = brace(res, b'/Font')
    if fd is None:
        m = re.search(rb'/Font\s+(\d+)\s+\d+\s+R', res); fd = deref(m.group(1)) if m else b''
    fonts = {}
    for name, ref in re.findall(rb'/([A-Za-z0-9#+.\-]+)\s+(\d+)\s+\d+\s+R', fd):
        fb = objs.get(int(ref), b'')
        tu = re.search(rb'/ToUnicode\s+(\d+)\s+\d+\s+R', fb)
        cm = {}
        if tu:
            s = decomp(objs.get(int(tu.group(1)), b''))
            if s: cm = parse_cmap(s)
        fonts[name] = (cm, b'Identity-H' in fb)
    return fonts

def contents(pb):
    m = re.search(rb'/Contents\s+(\d+)\s+\d+\s+R', pb)
    if m:
        return [decomp(objs.get(int(m.group(1)), b'')) or b'']
    m = re.search(rb'/Contents\s*\[(.*?)\]', pb, re.S)
    if m:
        o = []
        for r in re.findall(rb'(\d+)\s+\d+\s+R', m.group(1)):
            s = decomp(objs.get(int(r), b''))
            if s: o.append(s)
        return o
    return []

def unesc(lit):
    lit = re.sub(rb'\\([nrtbf()\\])', lambda x: {b'n': b'\n', b'r': b'\r', b't': b'\t', b'b': b'\b',
                                                  b'f': b'\f', b'(': b'(', b')': b')', b'\\': b'\\'}[x.group(1)], lit)
    lit = re.sub(rb'\\([0-7]{1,3})', lambda x: bytes([int(x.group(1), 8) & 0xFF]), lit)
    return lit

def show(codes, cm, two):
    s = ''
    if two:
        for i in range(0, len(codes) - 1, 2):
            s += cm.get((codes[i] << 8) | codes[i+1], '')
    else:
        for c in codes:
            s += cm.get(c, chr(c) if 32 <= c < 127 else '')
    return s

TOKEN = re.compile(rb'/([A-Za-z0-9#+.\-]+)\s+[-\d.]+\s+Tf|\(((?:[^()\\]|\\.)*)\)|<([0-9A-Fa-f\s]+)>|([-+]?[\d.]+)|(\bTJ\b|\bTj\b|\bTf\b|\bTm\b|\bTd\b|\bTD\b|\bT\*|\bET\b|\bBT\b)', re.S)

def page_text(pb):
    fonts = page_fonts(pb)
    cur, two = {}, False
    lines, buf = [], []
    last_y = None
    for s in contents(pb):
        stack = []
        for m in TOKEN.finditer(s):
            if m.group(1):
                cur, two = fonts.get(m.group(1), ({}, False))
            elif m.group(2) is not None:
                buf.append(show(list(unesc(m.group(2))), cur, two))
            elif m.group(3) is not None:
                hx = re.sub(rb'\s', b'', m.group(3))
                if len(hx) % 2: hx += b'0'
                buf.append(show([int(hx[i:i+2], 16) for i in range(0, len(hx), 2)], cur, two))
            elif m.group(4):
                try: stack.append(float(m.group(4)))
                except Exception: pass
            elif m.group(5):
                op = m.group(5)
                if op in (b'Td', b'TD'):
                    if len(stack) >= 2:
                        dy = stack[-1]
                        if dy != 0:
                            lines.append(''.join(buf)); buf = []
                elif op == b'Tm':
                    if len(stack) >= 6:
                        y = stack[-1]
                        if last_y is not None and abs(y - last_y) > 0.5:
                            lines.append(''.join(buf)); buf = []
                        last_y = y
                elif op == b'T*':
                    lines.append(''.join(buf)); buf = []
                elif op == b'ET':
                    lines.append(''.join(buf)); buf = []
                stack = []
    if buf: lines.append(''.join(buf))
    txt = '\n'.join(l.rstrip() for l in lines if l.strip())
    return txt

out = []
for pi, pn in enumerate(order, 1):
    t = page_text(objs.get(pn, b''))
    t = re.sub(r'[ \t]+', ' ', t)
    out.append(f"\n===== PAGE {pi} =====\n{t}")
res = ''.join(out)
open(outp, 'w', encoding='utf-8').write(res)
print('pages', len(order), 'chars', len(res))
