import re, zlib, sys, json
p = r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-129/input/materials/CN-25-05-TS-11 W02 ECF ECR release test_Chop.pdf"
data = open(p,'rb').read()

objs = {}
def decomp(body):
    sm = re.search(rb'stream\r?\n?(.*?)endstream', body, re.S)
    if not sm: return None
    raw = sm.group(1)
    if b'FlateDecode' in body[:600]:
        try: raw = zlib.decompress(raw)
        except Exception: return None
    return raw

for m in re.finditer(rb'(\d+)\s+0\s+obj(.*?)endobj', data, re.S):
    objs[int(m.group(1))] = m.group(2)

# expand object streams
for num, body in list(objs.items()):
    if b'/ObjStm' not in body[:400]: continue
    raw = decomp(body)
    if not raw: continue
    try:
        nfirst = int(re.search(rb'/N\s+(\d+)', body).group(1))
        first = int(re.search(rb'/First\s+(\d+)', body).group(1))
    except Exception: continue
    hdr = raw[:first].split()
    pairs = [(int(hdr[i]), int(hdr[i+1])) for i in range(0, 2*nfirst, 2)]
    for i,(onum,off) in enumerate(pairs):
        end = pairs[i+1][1]+first if i+1 < len(pairs) else len(raw)
        objs.setdefault(onum, raw[first+off:end])

print("total objs", len(objs), file=sys.stderr)

def objbody(ref):
    return objs.get(ref)

def parse_cmap(s):
    m = {}
    txt = s.decode('latin-1')
    for blk in re.findall(r'beginbfchar(.*?)endbfchar', txt, re.S):
        for src, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            try:
                ch = ''.join(chr(int(dst[i:i+4],16)) for i in range(0,len(dst),4))
            except Exception: ch=''
            m[int(src,16)] = ch
    for blk in re.findall(r'beginbfrange(.*?)endbfrange', txt, re.S):
        for lo, hi, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo_i, hi_i = int(lo,16), int(hi,16)
            base = int(dst,16)
            for k in range(lo_i, min(hi_i, lo_i+65535)+1):
                try: m[k] = chr(base + (k-lo_i))
                except Exception: pass
        for lo, hi, arr in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]', blk, re.S):
            items = re.findall(r'<([0-9A-Fa-f]+)>', arr)
            for idx, it in enumerate(items):
                try: m[int(lo,16)+idx] = ''.join(chr(int(it[i:i+4],16)) for i in range(0,len(it),4))
                except Exception: pass
    return m

# pages
pages = [ (n,b) for n,b in objs.items() if re.search(rb'/Type\s*/Page[^s]', b) ]
pages.sort()
print("pages found", len(pages), file=sys.stderr)

def resolve_fonts(res_dict_bytes):
    fonts = {}
    m = re.search(rb'/Font\s*<<(.*?)>>', res_dict_bytes, re.S)
    if not m:
        # indirect resources
        return fonts
    for name, ref in re.findall(rb'/([A-Za-z0-9_.+-]+)\s+(\d+)\s+0\s+R', m.group(1)):
        fonts[name.decode()] = int(ref)
    return fonts

out = []
for pnum, (onum, body) in enumerate(pages, 1):
    # resources
    fonts = {}
    rm = re.search(rb'/Resources\s+(\d+)\s+0\s+R', body)
    resb = objs.get(int(rm.group(1))) if rm else None
    if resb is None:
        rm2 = re.search(rb'/Resources\s*<<(.*)', body, re.S)
        resb = rm2.group(1) if rm2 else b''
    fonts = resolve_fonts(resb)
    # contents
    cm = re.search(rb'/Contents\s+(\d+)\s+0\s+R', body)
    streams = []
    if cm:
        streams.append(int(cm.group(1)))
    else:
        cm2 = re.search(rb'/Contents\s*\[(.*?)\]', body, re.S)
        if cm2:
            streams = [int(x) for x in re.findall(rb'(\d+)\s+0\s+R', cm2.group(1))]
    content = b''
    for s in streams:
        b2 = objs.get(s)
        if b2:
            r = decomp(b2)
            if r: content += r + b'\n'
    # font cmaps
    fmap = {}
    for name, fref in fonts.items():
        fb = objs.get(fref) or b''
        tu = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', fb)
        if tu:
            tb = objs.get(int(tu.group(1)))
            if tb:
                s2 = decomp(tb) or tb
                fmap[name] = parse_cmap(s2)
    # walk content
    cur = None
    buf = []
    for tok in re.finditer(rb'/([A-Za-z0-9_.+-]+)\s+[\d.]+\s+Tf|\[(.*?)\]\s*TJ|<([0-9A-Fa-f\s]*)>\s*Tj|(T\*|Td|TD|ET)', content, re.S):
        if tok.group(1):
            cur = tok.group(1).decode()
            continue
        if tok.group(4):
            if tok.group(4) in (b'Td', b'TD', b'T*', b'ET'):
                buf.append(' ')
            continue
        hexs = tok.group(2) or tok.group(3)
        if hexs is None: continue
        m = fmap.get(cur, {})
        for h in re.findall(rb'<([0-9A-Fa-f]+)>', hexs) if tok.group(2) else [hexs]:
            hs = re.sub(rb'\s', b'', h).decode()
            if len(hs) % 4: hs = hs.ljust((len(hs)//4+1)*4, '0')
            for i in range(0, len(hs), 4):
                gid = int(hs[i:i+4], 16)
                buf.append(m.get(gid, ''))
    txt = ''.join(buf)
    txt = re.sub(r'[ \t]+', ' ', txt)
    out.append((pnum, txt))

for pnum, txt in out:
    print(f"\n===== PAGE {pnum} =====")
    print(txt.strip())
