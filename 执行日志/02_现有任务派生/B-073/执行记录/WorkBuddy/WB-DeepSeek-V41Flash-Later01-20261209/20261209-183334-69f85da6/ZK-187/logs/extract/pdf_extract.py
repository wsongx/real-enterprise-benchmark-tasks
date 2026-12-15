# -*- coding: utf-8 -*-
"""Minimal read-only PDF text extractor (Type0/Identity + ToUnicode CMap).
Only reads the given PDF; writes plain text. No third-party deps.
"""
import re, sys, zlib, os

def load(path):
    return open(path, 'rb').read()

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

def parse_tounicode(cmap_bytes):
    txt = cmap_bytes.decode('latin-1', 'replace')
    mp = {}
    for blk in re.findall(r'beginbfchar(.*?)endbfchar', txt, re.S):
        for src, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            code = int(src, 16)
            u = ''.join(chr(int(dst[i:i+4], 16)) for i in range(0, len(dst), 4))
            mp[code] = u
    for blk in re.findall(r'beginbfrange(.*?)endbfrange', txt, re.S):
        for lo, hi, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            a, b = int(lo, 16), int(hi, 16)
            base = int(dst, 16)
            for i in range(a, min(b, a + 65535) + 1):
                mp[i] = chr(base + (i - a))
        for lo, hi, arr in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]', blk, re.S):
            a = int(lo, 16)
            items = re.findall(r'<([0-9A-Fa-f]+)>', arr)
            for i, it in enumerate(items):
                mp[a + i] = ''.join(chr(int(it[j:j+4], 16)) for j in range(0, len(it), 4))
    return mp

def ref(numstr):
    return int(numstr)

def page_fonts(objs, pageraw):
    """map /Fx -> (cmap dict, bytes_per_code)"""
    fonts = {}
    m = re.search(rb'/Font\s*<<(.*?)>>', pageraw, re.S)
    if not m:
        m2 = re.search(rb'/Resources\s+(\d+)\s+0\s+R', pageraw)
        if m2:
            rnum = int(m2.group(1))
            rraw = objs.get(rnum, (b'', None))[0]
            m = re.search(rb'/Font\s*<<(.*?)>>', rraw, re.S)
            if not m:
                m3 = re.search(rb'/Font\s+(\d+)\s+0\s+R', rraw)
                if m3:
                    fr = objs.get(int(m3.group(1)), (b'', None))[0]
                    m = re.match(rb'\s*<<(.*)>>\s*$', fr, re.S)
    if not m:
        return fonts
    body = m.group(1)
    for name, num in re.findall(rb'/(\w+)\s+(\d+)\s+0\s+R', body):
        fonts[name.decode()] = int(num)
    return fonts

def build_cmap(objs, fontnum):
    raw = objs.get(fontnum, (b'', None))[0]
    two_byte = b'/Identity-H' in raw or b'/Type0' in raw
    tu = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', raw)
    mp = {}
    if tu:
        st = get_stream(objs, int(tu.group(1)))
        if st:
            mp = parse_tounicode(st)
    if not mp:
        # descendant font ToUnicode
        df = re.search(rb'/DescendantFonts\s*\[\s*(\d+)\s+0\s+R', raw)
        if df:
            draw = objs.get(int(df.group(1)), (b'', None))[0]
            tu2 = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', draw)
            if tu2:
                st = get_stream(objs, int(tu2.group(1)))
                if st:
                    mp = parse_tounicode(st)
    return mp, two_byte

def unescape_pdf_string(s):
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5c and i + 1 < len(s):
            n = s[i+1]
            mp = {0x6e: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12,
                  0x28: 0x28, 0x29: 0x29, 0x5c: 0x5c}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                j = i + 1; oct_s = b''
                while j < len(s) and len(oct_s) < 3 and 0x30 <= s[j] <= 0x37:
                    oct_s += bytes([s[j]]); j += 1
                out.append(int(oct_s, 8) & 0xFF); i = j; continue
            i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def decode_with(mp, data, two_byte):
    out = []
    if two_byte:
        for i in range(0, len(data) - 1, 2):
            code = (data[i] << 8) | data[i+1]
            out.append(mp.get(code, ''))
    else:
        for b in data:
            out.append(mp.get(b, chr(b) if 32 <= b < 127 else ''))
    return ''.join(out)

TOKEN = re.compile(rb'/([^\s/\[\]<>()]+)|(-?\d*\.?\d+)|(\[)|(\])|<([0-9A-Fa-f\s]*)>|\(|(Tj|TJ|Tf|Td|TD|T\*|TL|BT|ET|\'|")')

def extract_page(objs, pageraw):
    # contents
    streams = []
    mc = re.search(rb'/Contents\s+(\d+)\s+0\s+R', pageraw)
    if mc:
        streams.append(int(mc.group(1)))
    else:
        mc = re.search(rb'/Contents\s*\[(.*?)\]', pageraw, re.S)
        if mc:
            for n in re.findall(rb'(\d+)\s+0\s+R', mc.group(1)):
                streams.append(int(n))
    fonts = page_fonts(objs, pageraw)
    cmaps = {}
    for nm, fn in fonts.items():
        cmaps[nm] = build_cmap(objs, fn)
    buf = b''
    for sn in streams:
        st = get_stream(objs, sn)
        if st:
            buf += st + b'\n'

    lines = []
    cur = []
    font = None
    # tokenize manually to handle strings
    i = 0
    n = len(buf)
    while i < n:
        c = buf[i:i+1]
        if c == b'(':
            # literal string
            depth = 1; j = i + 1; raw = bytearray()
            while j < n and depth > 0:
                ch = buf[j:j+1]
                if ch == b'\\':
                    raw += buf[j:j+2]; j += 2; continue
                if ch == b'(':
                    depth += 1
                elif ch == b')':
                    depth -= 1
                    if depth == 0:
                        j += 1; break
                raw += ch; j += 1
            data = unescape_pdf_string(bytes(raw))
            mp, tb = cmaps.get(font, ({}, True))
            cur.append(decode_with(mp, data, tb))
            i = j; continue
        if c == b'<':
            m = re.match(rb'<([0-9A-Fa-f\s]*)>', buf[i:])
            if m:
                hexs = re.sub(rb'\s', b'', m.group(1))
                if len(hexs) % 2:
                    hexs += b'0'
                try:
                    data = bytes.fromhex(hexs.decode())
                except Exception:
                    data = b''
                mp, tb = cmaps.get(font, ({}, True))
                cur.append(decode_with(mp, data, tb))
                i += m.end(); continue
            i += 1; continue
        if c == b'/':
            m = re.match(rb'/([^\s/\[\]<>(){}]+)', buf[i:])
            if m:
                name = m.group(1).decode('latin-1')
                tail = buf[i+m.end():i+m.end()+40]
                if re.match(rb'\s*[-\d.]+\s+Tf', tail) or re.search(rb'Tf', tail[:30]):
                    font = name
                i += m.end(); continue
            i += 1; continue
        if c in b'[]':
            i += 1; continue
        m = re.match(rb'(Td|TD|T\*|TJ|Tj|\'|")', buf[i:])
        if m:
            op = m.group(1)
            if op in (b'Td', b'TD', b'T*'):
                lines.append(''.join(cur)); cur = []
            elif op in (b"'", b'"'):
                lines.append(''.join(cur)); cur = []
            i += m.end(); continue
        i += 1
    lines.append(''.join(cur))
    txt = '\n'.join(x for x in lines if x.strip())
    return txt

def main(pdf, out):
    data = load(pdf)
    objs = find_objects(data)
    pages = []
    for num in sorted(objs):
        raw, st = objs[num]
        if re.search(rb'/Type\s*/Page[^s]', raw):
            pages.append(num)
    chunks = []
    for idx, pn in enumerate(pages, 1):
        raw = objs[pn][0]
        try:
            t = extract_page(objs, raw)
        except Exception as e:
            t = f'[extract error: {e}]'
        chunks.append(f'\n===== PAGE {idx} (obj {pn}) =====\n{t}')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(chunks))
    print('pages', len(pages), 'chars', sum(len(c) for c in chunks))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
