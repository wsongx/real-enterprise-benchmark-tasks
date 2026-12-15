import re, zlib, sys, json

path = sys.argv[1]
out = sys.argv[2]
data = open(path, 'rb').read()

# --- collect indirect objects ---
objs = {}
for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', data):
    num = int(m.group(1))
    start = m.end()
    e = data.find(b'endobj', start)
    objs[num] = data[start:e]

def stream_of(num):
    body = objs.get(num)
    if body is None:
        return None
    i = body.find(b'stream')
    if i < 0:
        return None
    j = i + 6
    if body[j:j+2] == b'\r\n':
        j += 2
    elif body[j:j+1] in (b'\n', b'\r'):
        j += 1
    k = body.find(b'endstream', j)
    raw = body[j:k]
    if b'FlateDecode' in body[:i]:
        try:
            raw = zlib.decompress(raw)
        except Exception:
            try:
                raw = zlib.decompressobj().decompress(raw)
            except Exception:
                return None
    return raw

def parse_tounicode(cmap_bytes):
    m = {}
    txt = cmap_bytes
    for blk in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for pair in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk.group(1)):
            src = int(pair.group(1), 16)
            dsthex = pair.group(2).decode()
            s = ''.join(chr(int(dsthex[i:i+4], 16)) for i in range(0, len(dsthex), 4))
            m[src] = s
    for blk in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        seg = blk.group(1)
        for r in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', seg):
            lo = int(r.group(1), 16); hi = int(r.group(2), 16)
            dsthex = r.group(3).decode()
            base = int(dsthex[:4], 16) if len(dsthex) >= 4 else int(dsthex, 16)
            for k in range(lo, min(hi, lo + 65535) + 1):
                m[k] = chr(base + (k - lo))
    return m

# --- fonts: map font resource name -> tounicode dict, per page via /Resources /Font ---
font_tounicode = {}
for num, body in objs.items():
    if b'/ToUnicode' in body:
        mm = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', body)
        if mm:
            cm = stream_of(int(mm.group(1)))
            if cm:
                font_tounicode[num] = parse_tounicode(cm)

# page objects
pages = []
for num, body in objs.items():
    if re.search(rb'/Type\s*/Page\b', body):
        pages.append(num)
pages.sort()

def font_map_for_page(body):
    res = None
    mm = re.search(rb'/Resources\s+(\d+)\s+0\s+R', body)
    if mm:
        res = objs.get(int(mm.group(1)), b'')
    else:
        mm = re.search(rb'/Resources\s*<<(.*?)>>\s*/Type', body, re.S)
        res = mm.group(1) if mm else b''
    fmap = {}
    if res:
        fm = re.search(rb'/Font\s*<<(.*?)>>', res, re.S)
        inner = None
        if fm:
            inner = fm.group(1)
        else:
            fr = re.search(rb'/Font\s+(\d+)\s+0\s+R', res)
            if fr:
                inner = objs.get(int(fr.group(1)), b'')
        if inner:
            for e in re.finditer(rb'/([A-Za-z0-9_.+-]+)\s+(\d+)\s+0\s+R', inner):
                fmap[e.group(1).decode()] = int(e.group(2))
    return fmap

def decode_str(s, cmap):
    if cmap:
        out = []
        for i in range(0, len(s) - 1, 2):
            code = (s[i] << 8) | s[i + 1]
            out.append(cmap.get(code, ''))
        return ''.join(out)
    return s.decode('latin-1')

def unescape(lit):
    res = bytearray(); i = 0
    while i < len(lit):
        c = lit[i]
        if c == 0x5c and i + 1 < len(lit):
            n = lit[i+1]
            mp = {0x6e: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12}
            if n in mp:
                res.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                oct_digits = lit[i+1:i+4]
                res.append(int(oct_digits, 8) & 0xFF); i += 1 + len(oct_digits); continue
            res.append(n); i += 2; continue
        res.append(c); i += 1
    return bytes(res)

lines_out = []
for pi, pnum in enumerate(pages, 1):
    body = objs[pnum]
    fmap = font_map_for_page(body)
    contents = b''
    mm = re.search(rb'/Contents\s+(\d+)\s+0\s+R', body)
    if mm:
        ref = int(mm.group(1))
        inner = objs.get(ref, b'')
        if inner.strip()[:1] == b'[':
            for r in re.finditer(rb'(\d+)\s+0\s+R', inner):
                contents += (stream_of(int(r.group(1))) or b'') + b'\n'
        else:
            contents = stream_of(ref) or b''
    else:
        mm = re.search(rb'/Contents\s*\[(.*?)\]', body, re.S)
        if mm:
            for r in re.finditer(rb'(\d+)\s+0\s+R', mm.group(1)):
                contents += (stream_of(int(r.group(1))) or b'') + b'\n'
    lines_out.append('\n===== PAGE %d =====' % pi)
    cur = {}
    cur_y = None
    cur_x = 0.0
    buf = ['']

    pat = (rb'/(?P<font>[A-Za-z0-9_.+-]+)\s+[\d.]+\s+Tf'
           rb'|\((?:\\.|[^\\()])*\)\s*Tj'
           rb'|\[(?P<tjarr>(?:\((?:\\.|[^\\()])*\)|[^\[\]])*)\]\s*TJ'
           rb'|<(?P<hex>[0-9A-Fa-f\s]+)>\s*Tj'
           rb'|(?P<tstar>T\*)'
           rb'|(?P<tdx>-?[\d.]+)\s+(?P<tdy>-?[\d.]+)\s+(?:Td|TD)'
           rb'|(?P<tma>-?[\d.]+)\s+(?P<tmb>-?[\d.]+)\s+(?P<tmc>-?[\d.]+)\s+'
           rb'(?P<tmd>-?[\d.]+)\s+(?P<tme>-?[\d.]+)\s+(?P<tmf>-?[\d.]+)\s+Tm'
           rb'|(?P<bt>BT)')
    toks = re.finditer(pat, contents, re.S)

    def flush():
        if buf[0].strip():
            lines_out.append(buf[0])
        buf[0] = ''

    for t in toks:
        g = t.groupdict()
        if g['font']:
            cur = font_tounicode.get(fmap.get(g['font'].decode(), -1), {})
        elif t.group(0).endswith(b'Tj') and t.group(0).startswith(b'('):
            lit = t.group(0)[1:t.group(0).rindex(b')')]
            buf[0] += decode_str(unescape(lit), cur)
        elif g['tjarr'] is not None:
            for el in re.finditer(rb'\((?:\\.|[^\\()])*\)|<([0-9A-Fa-f\s]+)>', g['tjarr'], re.S):
                s = el.group(0)
                if s.startswith(b'('):
                    buf[0] += decode_str(unescape(s[1:-1]), cur)
                else:
                    hx = re.sub(rb'\s', b'', el.group(1)).decode()
                    if len(hx) % 2:
                        hx += '0'
                    buf[0] += decode_str(bytes.fromhex(hx), cur)
        elif g['hex']:
            hx = re.sub(rb'\s', b'', g['hex']).decode()
            if len(hx) % 2:
                hx += '0'
            buf[0] += decode_str(bytes.fromhex(hx), cur)
        elif g['tstar']:
            flush()
        elif g['tdx'] is not None:
            ny = (cur_y or 0.0) + float(g['tdy'])
            if cur_y is not None and abs(ny - cur_y) > 1.0:
                flush()
            cur_y = ny
            cur_x += float(g['tdx'])
        elif g['tmf'] is not None:
            ny = float(g['tmf'])
            nx = float(g['tme'])
            if cur_y is not None and abs(ny - cur_y) > 1.0:
                flush()
            cur_y = ny
            cur_x = nx
        elif g['bt']:
            flush()
            cur_y = None
            cur_x = 0.0
    flush()

open(out, 'w', encoding='utf-8').write('\n'.join(lines_out))
print('pages', len(pages), 'fonts_with_tounicode', len(font_tounicode), 'chars', sum(len(x) for x in lines_out))
