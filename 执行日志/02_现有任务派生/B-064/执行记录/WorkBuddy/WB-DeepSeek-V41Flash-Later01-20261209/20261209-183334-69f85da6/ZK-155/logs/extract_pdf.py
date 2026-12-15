import re, zlib, struct, sys

sys.stdout.reconfigure(encoding='utf-8')
PDF = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-155\input\materials\QZKHW-GL-512 微电源模块供货版本和ZZKK出具原则管理办法 A.0 2024.11.07.pdf"
data = open(PDF, 'rb').read()

objs = {}
for m in re.finditer(rb'(\d+)\s+0\s+obj\b(.*?)\bendobj', data, re.S):
    objs[int(m.group(1))] = m.group(2)

def stream_of(b):
    i = b.find(b'stream')
    if i < 0: return None
    j = b.find(b'endstream', i)
    return b[i+6:j].lstrip(b'\r\n')

def decompress(b):
    r = stream_of(b)
    if r is None: return None
    if b'FlateDecode' in b.split(b'stream', 1)[0]:
        try: return zlib.decompress(r)
        except Exception: return None
    return r

for num, body in list(objs.items()):
    if b'/ObjStm' not in body.split(b'stream', 1)[0]: continue
    dec = decompress(body)
    if not dec: continue
    n = int(re.search(rb'/N\s+(\d+)', body).group(1))
    first = int(re.search(rb'/First\s+(\d+)', body).group(1))
    head = dec[:first].split()
    pairs = [(int(head[i]), int(head[i+1])) for i in range(0, 2*n, 2)]
    for idx, (on, off) in enumerate(pairs):
        end = pairs[idx+1][1] + first if idx+1 < len(pairs) else len(dec)
        objs[on] = dec[first+off:end]

def get(n): return objs.get(n, b'')

def parse_ttf_cmap(font):
    if font[:4] not in (b'\x00\x01\x00\x00', b'true', b'OTTO'): return {}
    numTables = struct.unpack('>H', font[4:6])[0]
    cmap_off = None
    for i in range(numTables):
        off = 12 + 16*i
        if font[off:off+4] == b'cmap':
            cmap_off = struct.unpack('>I', font[off+8:off+12])[0]; break
    if cmap_off is None: return {}
    n = struct.unpack('>H', font[cmap_off+2:cmap_off+4])[0]
    subs = []
    for i in range(n):
        rec = cmap_off + 4 + 8*i
        pid, eid, off = struct.unpack('>HHI', font[rec:rec+8])
        sub = cmap_off + off
        fmt = struct.unpack('>H', font[sub:sub+2])[0]
        subs.append((fmt, sub))
    g2u = {}
    for fmt, sub in subs:
        if fmt == 12:
            ng = struct.unpack('>I', font[sub+12:sub+16])[0]
            for i in range(ng):
                g = sub + 16 + 12*i
                sc, ec, sg = struct.unpack('>III', font[g:g+12])
                for k in range(min(ec - sc + 1, 70000)):
                    g2u.setdefault(sg + k, sc + k)
        elif fmt == 4:
            segX2 = struct.unpack('>H', font[sub+6:sub+8])[0]
            seg = segX2 // 2
            end = sub + 14
            start = end + segX2 + 2
            delta = start + segX2
            rng = delta + segX2
            for i in range(seg):
                e = struct.unpack('>H', font[end+2*i:end+2*i+2])[0]
                s = struct.unpack('>H', font[start+2*i:start+2*i+2])[0]
                d = struct.unpack('>h', font[delta+2*i:delta+2*i+2])[0]
                ro = struct.unpack('>H', font[rng+2*i:rng+2*i+2])[0]
                for c in range(s, min(e, 0xFFFE) + 1):
                    if ro == 0:
                        gid = (c + d) & 0xFFFF
                    else:
                        gi = rng + 2*i + ro + 2*(c - s)
                        if gi + 2 > len(font): continue
                        gid = struct.unpack('>H', font[gi:gi+2])[0]
                        if gid: gid = (gid + d) & 0xFFFF
                    if gid: g2u.setdefault(gid, c)
    return g2u

# CIDFont object -> gid:unicode
cidfont_maps = {}
for num, body in objs.items():
    head = body.split(b'stream', 1)[0]
    m = re.search(rb'/FontFile2\s+(\d+)\s+0\s+R', head)
    if not m: continue
    fd = decompress(get(int(m.group(1))))
    if fd:
        cidfont_maps[num] = parse_ttf_cmap(fd)

# Type0 font -> cidfont map
type0 = {}
for num, body in objs.items():
    head = body.split(b'stream', 1)[0]
    d = re.search(rb'/DescendantFonts\s*\[\s*(\d+)\s+0\s+R', head)
    if d:
        type0[num] = cidfont_maps.get(int(d.group(1)), {})

def font_dict(resb):
    i = resb.find(b'/Font')
    if i < 0: return {}
    j = resb.find(b'<<', i)
    if j < 0: return {}
    depth = 0; k = j
    while k < len(resb):
        if resb[k:k+2] == b'<<': depth += 1; k += 2; continue
        if resb[k:k+2] == b'>>':
            depth -= 1; k += 2
            if depth == 0: break
            continue
        k += 1
    inner = resb[j+2:k-2]
    return {n.decode(): int(v) for n, v in re.findall(rb'/(\w+)\s+(\d+)\s+0\s+R', inner)}

def page_text(pnum):
    b = get(pnum)
    res = re.search(rb'/Resources\s*(\d+)\s+0\s+R', b)
    if res:
        resb = get(int(res.group(1)))
    else:
        i = b.find(b'/Resources')
        resb = b[i:i+600]
    fonts = font_dict(resb)
    c = re.search(rb'/Contents\s+(\d+)\s+0\s+R', b)
    content = decompress(get(int(c.group(1)))) if c else b''
    if not content: return '', fonts
    out = []
    cur = None
    pat = re.compile(rb'/(\w+)\s+([\d.]+)\s+Tf|<([0-9A-Fa-f]+)>\s*Tj|\[((?:[^\[\]\\]|\\.)*)\]\s*TJ|(T\*|Td|TD|ET|BT)')
    for tok in pat.finditer(content):
        if tok.group(1):
            ref = fonts.get(tok.group(1).decode())
            cur = type0.get(ref, cidfont_maps.get(ref, {}))
        elif tok.group(3):
            hx = tok.group(3)
            if len(hx) % 4: hx = hx[:len(hx)//4*4]
            for i in range(0, len(hx), 4):
                gid = int(hx[i:i+4], 16)
                ch = (cur or {}).get(gid)
                out.append(chr(ch) if ch else '\uFFFD')
        elif tok.group(4) is not None:
            inner = tok.group(4)
            for hm in re.finditer(rb'<([0-9A-Fa-f]+)>', inner):
                hx = hm.group(1)
                if len(hx) % 4: hx = hx[:len(hx)//4*4]
                for i in range(0, len(hx), 4):
                    gid = int(hx[i:i+4], 16)
                    ch = (cur or {}).get(gid)
                    out.append(chr(ch) if ch else '\uFFFD')
            for pm in re.finditer(rb'\(((?:[^()\\]|\\.)*)\)', inner):
                out.append(pm.group(1).decode('latin-1'))
        else:
            out.append('\n')
    return ''.join(out), fonts

pages = []
def walk(num):
    b = get(num)
    if b'/Kids' in b:
        kids = re.search(rb'/Kids\s*\[(.*?)\]', b, re.S)
        if kids:
            for k in re.findall(rb'(\d+)\s+0\s+R', kids.group(1)):
                walk(int(k))
    else:
        pages.append(num)

walk(int(re.search(rb'/Pages\s+(\d+)\s+0\s+R', get(1)).group(1)))

print('CMP', {k: len(v) for k, v in cidfont_maps.items()}, 'TYPE0', {k: len(v) for k, v in type0.items()})
for i, p in enumerate(pages, 1):
    t, f = page_text(p)
    print('=' * 25, 'PAGE', i, 'obj', p, 'fonts', f, 'chars', len(t))
    print(t)
