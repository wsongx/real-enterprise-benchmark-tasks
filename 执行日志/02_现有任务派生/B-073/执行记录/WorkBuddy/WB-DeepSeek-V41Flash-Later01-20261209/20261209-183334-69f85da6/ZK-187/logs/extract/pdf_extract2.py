# -*- coding: utf-8 -*-
"""Read-only PDF text extractor v2: position-aware line rebuilding.
Type0/Identity-H + ToUnicode CMap. No third-party deps. Read-only.
"""
import re, sys, zlib, os

def find_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        e = data.find(b'endobj', start)
        if e < 0:
            continue
        body = data[start:e]
        sm = re.search(rb'stream\r?\n', body)
        stream = None
        raw = body
        if sm:
            s = sm.end()
            em = body.rfind(b'endstream')
            if em > s:
                stream = body[s:em]
            raw = body[:sm.start()]
        objs[num] = (raw, stream)
    return objs

def get_stream(objs, num):
    if num not in objs:
        return None
    raw, st = objs[num]
    if st is None:
        return None
    if b'/FlateDecode' in raw:
        try:
            return zlib.decompress(st)
        except Exception:
            try:
                return zlib.decompressobj().decompress(st)
            except Exception:
                return None
    return st

def parse_tounicode(b):
    txt = b.decode('latin-1', 'replace')
    mp = {}
    for blk in re.findall(r'beginbfchar(.*?)endbfchar', txt, re.S):
        for src, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            mp[int(src, 16)] = ''.join(chr(int(dst[i:i+4], 16)) for i in range(0, len(dst), 4))
    for blk in re.findall(r'beginbfrange(.*?)endbfrange', txt, re.S):
        for lo, hi, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            a, b2 = int(lo, 16), int(hi, 16)
            base = int(dst, 16)
            for i in range(a, min(b2, a + 65535) + 1):
                mp[i] = chr(base + (i - a))
        for lo, hi, arr in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]', blk, re.S):
            a = int(lo, 16)
            for i, it in enumerate(re.findall(r'<([0-9A-Fa-f]+)>', arr)):
                mp[a + i] = ''.join(chr(int(it[j:j+4], 16)) for j in range(0, len(it), 4))
    return mp

def unescape(s):
    out = bytearray(); i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5c and i + 1 < len(s):
            n = s[i+1]
            mp = {0x6e:10,0x72:13,0x74:9,0x62:8,0x66:12,0x28:0x28,0x29:0x29,0x5c:0x5c}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                j = i+1; o = b''
                while j < len(s) and len(o) < 3 and 0x30 <= s[j] <= 0x37:
                    o += bytes([s[j]]); j += 1
                out.append(int(o, 8) & 0xFF); i = j; continue
            i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def decode_with(mp, data, two_byte):
    if two_byte:
        return ''.join(mp.get((data[i] << 8) | data[i+1], '') for i in range(0, len(data)-1, 2))
    return ''.join(mp.get(b, chr(b) if 32 <= b < 127 else '') for b in data)

def resolve_res(objs, raw):
    m = re.search(rb'/Resources\s+(\d+)\s+0\s+R', raw)
    if m:
        return objs.get(int(m.group(1)), (b'', None))[0]
    m = re.search(rb'/Resources\s*<<', raw)
    if m:
        # naive: take balanced-ish slice
        return raw[m.start():]
    return b''

def page_fonts(objs, raw):
    res = resolve_res(objs, raw)
    fonts = {}
    m = re.search(rb'/Font\s*<<(.*?)>>', res, re.S)
    if m:
        for name, num in re.findall(rb'/([^\s/<>\[\]]+)\s+(\d+)\s+0\s+R', m.group(1)):
            fonts[name.decode('latin-1')] = int(num)
    else:
        m = re.search(rb'/Font\s+(\d+)\s+0\s+R', res)
        if m:
            fr = objs.get(int(m.group(1)), (b'', None))[0]
            for name, num in re.findall(rb'/([^\s/<>\[\]]+)\s+(\d+)\s+0\s+R', fr):
                fonts[name.decode('latin-1')] = int(num)
    return fonts

def build_cmap(objs, fontnum):
    raw = objs.get(fontnum, (b'', None))[0]
    two = b'/Identity-H' in raw or b'/Type0' in raw
    mp = {}
    for m in re.finditer(rb'/ToUnicode\s+(\d+)\s+0\s+R', raw):
        st = get_stream(objs, int(m.group(1)))
        if st:
            mp.update(parse_tounicode(st))
    if not mp:
        for m in re.finditer(rb'/DescendantFonts\s*\[\s*(\d+)\s+0\s+R', raw):
            d = objs.get(int(m.group(1)), (b'', None))[0]
            for m2 in re.finditer(rb'/ToUnicode\s+(\d+)\s+0\s+R', d):
                st = get_stream(objs, int(m2.group(1)))
                if st:
                    mp.update(parse_tounicode(st))
    return mp, two

NUM = rb'[-+]?\d*\.?\d+'

def extract_page(objs, pageraw):
    streams = []
    mc = re.search(rb'/Contents\s+(\d+)\s+0\s+R', pageraw)
    if mc:
        streams.append(int(mc.group(1)))
    else:
        mc = re.search(rb'/Contents\s*\[(.*?)\]', pageraw, re.S)
        if mc:
            streams += [int(x) for x in re.findall(rb'(\d+)\s+0\s+R', mc.group(1))]
    fonts = page_fonts(objs, pageraw)
    cmaps = {nm: build_cmap(objs, fn) for nm, fn in fonts.items()}
    buf = b''
    for sn in streams:
        st = get_stream(objs, sn)
        if st:
            buf += st + b'\n'

    runs = []  # (y, x, text)
    tm = [1,0,0,1,0,0]
    tlm = [1,0,0,1,0,0]
    leading = 0.0
    font = None
    stack = []
    i, n = 0, len(buf)

    def mul(a, b):
        return [a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
                a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3],
                a[4]*b[0]+a[5]*b[2]+b[4], a[4]*b[1]+a[5]*b[3]+b[5]]

    while i < n:
        c = buf[i:i+1]
        if c == b'(':
            depth = 1; j = i+1; raw = bytearray()
            while j < n and depth > 0:
                ch = buf[j:j+1]
                if ch == b'\\':
                    raw += buf[j:j+2]; j += 2; continue
                if ch == b'(': depth += 1
                elif ch == b')':
                    depth -= 1
                    if depth == 0:
                        j += 1; break
                raw += ch; j += 1
            data = unescape(bytes(raw))
            mp, tb = cmaps.get(font, ({}, True))
            t = decode_with(mp, data, tb)
            if t.strip():
                runs.append((round(tm[5], 1), round(tm[4], 1), t))
            i = j; continue
        if c == b'<':
            m = re.match(rb'<([0-9A-Fa-f\s]*)>', buf[i:])
            if m:
                h = re.sub(rb'\s', b'', m.group(1))
                if len(h) % 2: h += b'0'
                try: data = bytes.fromhex(h.decode())
                except Exception: data = b''
                mp, tb = cmaps.get(font, ({}, True))
                t = decode_with(mp, data, tb)
                if t.strip():
                    runs.append((round(tm[5], 1), round(tm[4], 1), t))
                i += m.end(); continue
            i += 1; continue
        if c == b'/':
            m = re.match(rb'/([^\s/\[\]<>(){}]+)', buf[i:])
            if m:
                name = m.group(1).decode('latin-1')
                tail = buf[i+m.end():i+m.end()+30]
                if re.match(rb'\s*' + NUM + rb'\s+Tf', tail):
                    font = name
                i += m.end(); continue
            i += 1; continue
        # operator / numbers
        m = re.match(rb'(Tf|Td|TD|T\*|TL|Tm|BT|ET|TJ|Tj|\'|")', buf[i:])
        if m:
            op = m.group(1)
            pre = buf[max(0, i-200):i]
            nums = re.findall(NUM, pre)
            if op == b'BT':
                tm = [1,0,0,1,0,0]; tlm = [1,0,0,1,0,0]
            elif op == b'Tm' and len(nums) >= 6:
                v = [float(x) for x in nums[-6:]]
                tm = v[:]; tlm = v[:]
            elif op in (b'Td', b'TD') and len(nums) >= 2:
                tx, ty = float(nums[-2]), float(nums[-1])
                if op == b'TD':
                    leading = -ty
                tlm = mul([1,0,0,1,tx,ty], tlm); tm = tlm[:]
            elif op == b'T*':
                tlm = mul([1,0,0,1,0,-leading], tlm); tm = tlm[:]
            elif op == b'TL' and nums:
                leading = float(nums[-1])
            i += m.end(); continue
        i += 1

    # group into lines by y
    if not runs:
        return ''
    runs.sort(key=lambda r: (-r[0], r[1]))
    lines = []
    cur_y = None
    cur = []
    for y, x, t in runs:
        if cur_y is None or abs(y - cur_y) <= 2.0:
            cur.append((x, t))
            if cur_y is None: cur_y = y
        else:
            cur.sort(key=lambda p: p[0])
            lines.append(''.join(p[1] for p in cur))
            cur = [(x, t)]; cur_y = y
    if cur:
        cur.sort(key=lambda p: p[0])
        lines.append(''.join(p[1] for p in cur))
    return '\n'.join(l for l in lines if l.strip())

def walk_pages(objs, data):
    pages = []
    # page tree order if available
    root = None
    m = re.search(rb'/Type\s*/Catalog', data)
    if m:
        om = None
        for mm in re.finditer(rb'(\d+)\s+0\s+obj', data[:m.start()]):
            om = int(mm.group(1))
        if om:
            craw = objs.get(om, (b'', None))[0]
            pm = re.search(rb'/Pages\s+(\d+)\s+0\s+R', craw)
            if pm:
                root = int(pm.group(1))
    seen = set()
    def walk(num):
        if num in seen: return
        seen.add(num)
        raw = objs.get(num, (b'', None))[0]
        if re.search(rb'/Type\s*/Page[^s]', raw):
            pages.append(num); return
        km = re.search(rb'/Kids\s*\[(.*?)\]', raw, re.S)
        if km:
            for k in re.findall(rb'(\d+)\s+0\s+R', km.group(1)):
                walk(int(k))
    if root:
        walk(root)
    if not pages:
        for num in sorted(objs):
            if re.search(rb'/Type\s*/Page[^s]', objs[num][0]):
                pages.append(num)
    return pages

def main(pdf, out):
    data = open(pdf, 'rb').read()
    objs = find_objects(data)
    pages = walk_pages(objs, data)
    chunks = []
    for idx, pn in enumerate(pages, 1):
        try:
            t = extract_page(objs, objs[pn][0])
        except Exception as e:
            t = f'[extract error: {e}]'
        chunks.append(f'\n===== PAGE {idx} (obj {pn}) =====\n{t}')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write('\n'.join(chunks))
    print('pages', len(pages), 'chars', sum(len(c) for c in chunks))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
