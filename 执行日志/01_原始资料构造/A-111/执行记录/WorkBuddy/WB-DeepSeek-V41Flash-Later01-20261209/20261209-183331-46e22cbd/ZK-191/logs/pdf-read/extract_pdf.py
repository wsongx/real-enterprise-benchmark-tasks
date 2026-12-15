# -*- coding: utf-8 -*-
"""Minimal read-only PDF text extractor (pure stdlib) for one local PDF.
Only reads the given file; writes text output. No external deps.
"""
import re, sys, zlib, io

def load_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b(.*?)\bendobj', data, re.S):
        num = int(m.group(1)); body = m.group(3)
        objs[num] = body
    return objs

def get_stream(body):
    i = body.find(b'stream')
    if i < 0:
        return None, body
    dic = body[:i]
    j = i + 6
    if body[j:j+2] == b'\r\n': j += 2
    elif body[j:j+1] in (b'\n', b'\r'): j += 1
    k = body.rfind(b'endstream')
    raw = body[j:k] if k > 0 else body[j:]
    if b'/FlateDecode' in dic:
        try:
            raw = zlib.decompress(raw)
        except Exception:
            try:
                raw = zlib.decompressobj().decompress(raw)
            except Exception:
                return None, dic
    return raw, dic

def refs_in(dic, key):
    m = re.search(key.encode() + rb'\s*(\[[^\]]*\]|\d+\s+\d+\s+R)', dic, re.S)
    if not m: return []
    seg = m.group(1)
    return [int(x) for x in re.findall(rb'(\d+)\s+\d+\s+R', seg)]

def dict_value(dic, key):
    m = re.search(key.encode() + rb'\s*<<', dic)
    if not m: return None
    start = m.end() - 2
    depth = 0; i = start
    while i < len(dic):
        if dic[i:i+2] == b'<<': depth += 1; i += 2; continue
        if dic[i:i+2] == b'>>':
            depth -= 1; i += 2
            if depth == 0: return dic[start:i]
            continue
        i += 1
    return None

def resolve(objs, body, key):
    """Return the dictionary for key, following one indirect ref if needed."""
    m = re.search(key.encode() + rb'\s*(\d+)\s+\d+\s+R', body)
    if m:
        tgt = objs.get(int(m.group(1)))
        return tgt
    return dict_value(body, key)

def parse_tounicode(cmap_bytes):
    mapping = {}
    txt = cmap_bytes
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            code = int(a, 16)
            try:
                s = bytes.fromhex(b.decode()).decode('utf-16-be', 'ignore')
            except Exception:
                s = ''
            mapping[code] = s
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        seg = m.group(1)
        for a, b, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', seg):
            lo, hi = int(a, 16), int(b, 16)
            base = bytes.fromhex(c.decode()).decode('utf-16-be', 'ignore')
            if not base: continue
            for off in range(0, min(hi - lo + 1, 65536)):
                mapping[lo + off] = chr(ord(base[0]) + off) + base[1:]
    return mapping

def font_map(objs, fontnum):
    body = objs.get(fontnum, b'')
    if b'/ToUnicode' in body:
        m = re.search(rb'/ToUnicode\s+(\d+)\s+\d+\s+R', body)
        if m:
            tbody = objs.get(int(m.group(1)))
            if tbody is not None:
                raw, _ = get_stream(tbody)
                if raw:
                    return parse_tounicode(raw), (b'/Type0' in body)
    return {}, (b'/Type0' in body)

def decode_string(raw, cmap, two_byte):
    out = []
    if two_byte:
        for i in range(0, len(raw) - 1, 2):
            code = (raw[i] << 8) | raw[i+1]
            out.append(cmap.get(code, ''))
    else:
        for ch in raw:
            out.append(cmap.get(ch, chr(ch) if 32 <= ch < 127 else ''))
    return ''.join(out)

def unescape_literal(s):
    res = bytearray(); i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5c and i + 1 < len(s):
            n = s[i+1]
            mp = {0x6e: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12, 0x28: 40, 0x29: 41, 0x5c: 92}
            if n in mp:
                res.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                oct_digits = s[i+1:i+4]
                m = re.match(rb'[0-7]{1,3}', oct_digits)
                res.append(int(m.group(0), 8) & 0xFF); i += 1 + len(m.group(0)); continue
            i += 2; continue
        res.append(c); i += 1
    return bytes(res)

def extract_text(content, fonts):
    out = []
    cur = ({}, False)
    i = 0; n = len(content)
    pending = []
    while i < n:
        c = content[i:i+1]
        if c == b'(':
            depth = 1; j = i + 1
            while j < n and depth:
                if content[j:j+1] == b'\\': j += 2; continue
                if content[j:j+1] == b'(': depth += 1
                elif content[j:j+1] == b')': depth -= 1
                j += 1
            pending.append(('str', unescape_literal(content[i+1:j-1])))
            i = j; continue
        if c == b'<' and content[i:i+2] != b'<<':
            j = content.find(b'>', i)
            if j < 0: break
            hexs = re.sub(rb'[^0-9A-Fa-f]', b'', content[i+1:j])
            if len(hexs) % 2: hexs += b'0'
            pending.append(('str', bytes.fromhex(hexs.decode())))
            i = j + 1; continue
        if c == b'<':
            i += 2; continue
        if c == b'>':
            i += 2; continue
        if c == b'[':
            pending.append(('arr_start', b'')); i += 1; continue
        if c == b']':
            pending.append(('arr_end', b'')); i += 1; continue
        if c in b' \t\r\n':
            i += 1; continue
        m = re.match(rb'[A-Za-z\'"*]+', content[i:])
        if m:
            op = m.group(0); i += len(op)
            if op == b'Tf':
                for k in range(len(pending) - 1, -1, -1):
                    if pending[k][0] == 'name':
                        cur = fonts.get(pending[k][1].decode('latin1'), ({}, False)); break
            elif op in (b'Tj', b"'", b'"'):
                for k in range(len(pending) - 1, -1, -1):
                    if pending[k][0] == 'str':
                        out.append(decode_string(pending[k][1], cur[0], cur[1])); break
                if op != b'Tj':
                    out.append('\n')
            elif op == b'TJ':
                seg = []
                started = False
                for kind, val in pending:
                    if kind == 'arr_start': seg = []; started = True
                    elif kind == 'str' and started: seg.append(decode_string(val, cur[0], cur[1]))
                out.append(''.join(seg))
            elif op in (b'Td', b'TD', b'T*', b'ET', b'BT'):
                out.append('\n')
            pending = []
            continue
        m = re.match(rb'/[^\s/\[\]<>()]+', content[i:])
        if m:
            pending.append(('name', m.group(0)[1:])); i += len(m.group(0)); continue
        m = re.match(rb'[-+0-9.]+', content[i:])
        if m:
            pending.append(('num', m.group(0))); i += len(m.group(0)); continue
        i += 1
    text = ''.join(out)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]+\n', '\n', text)
    return text

def main(path, outpath):
    data = open(path, 'rb').read()
    objs = load_objects(data)
    pages = []
    for num, body in objs.items():
        head = body[:600]
        if re.search(rb'/Type\s*/Page[^s]', head):
            pages.append(num)
    pages.sort()
    report = []
    chunks = []
    for idx, pnum in enumerate(pages, 1):
        pbody = objs[pnum]
        res = resolve(objs, pbody, '/Resources')
        fonts = {}
        if res:
            fdict = dict_value(res, '/Font')
            if fdict:
                for name, onum in re.findall(rb'/([^\s/\[\]<>]+)\s+(\d+)\s+\d+\s+R', fdict):
                    fonts[name.decode('latin1')] = font_map(objs, int(onum))
        cnums = refs_in(pbody, '/Contents')
        content = b''
        for cn in cnums:
            raw, _ = get_stream(objs.get(cn, b''))
            if raw: content += raw + b'\n'
        txt = extract_text(content, fonts)
        chunks.append('\n\n===== PAGE %d (obj %d) =====\n' % (idx, pnum) + txt)
        report.append('page %d obj %d fonts=%s content_objs=%s chars=%d' % (idx, pnum, list(fonts.keys()), cnums, len(txt)))
    io.open(outpath, 'w', encoding='utf-8').write('\n'.join(chunks))
    print('\n'.join(report))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
