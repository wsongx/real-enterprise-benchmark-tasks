# -*- coding: utf-8 -*-
"""Read-only PDF text extractor (pure stdlib), line-aware for one local PDF."""
import re, sys, zlib, io

def load_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b(.*?)\bendobj', data, re.S):
        objs[int(m.group(1))] = m.group(3)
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
            try: raw = zlib.decompressobj().decompress(raw)
            except Exception: return None, dic
    return raw, dic

def refs_in(dic, key):
    m = re.search(key.encode() + rb'\s*(\[[^\]]*\]|\d+\s+\d+\s+R)', dic, re.S)
    if not m: return []
    return [int(x) for x in re.findall(rb'(\d+)\s+\d+\s+R', m.group(1))]

def dict_value(dic, key):
    m = re.search(key.encode() + rb'\s*<<', dic)
    if not m: return None
    start = m.end() - 2; depth = 0; i = start
    while i < len(dic):
        if dic[i:i+2] == b'<<': depth += 1; i += 2; continue
        if dic[i:i+2] == b'>>':
            depth -= 1; i += 2
            if depth == 0: return dic[start:i]
            continue
        i += 1
    return None

def resolve(objs, body, key):
    m = re.search(key.encode() + rb'\s*(\d+)\s+\d+\s+R', body)
    if m: return objs.get(int(m.group(1)))
    return dict_value(body, key)

def parse_tounicode(b):
    mapping = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', b, re.S):
        for a, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            try: mapping[int(a,16)] = bytes.fromhex(c.decode()).decode('utf-16-be','ignore')
            except Exception: mapping[int(a,16)] = ''
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', b, re.S):
        for a, c, d in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            lo, hi = int(a,16), int(c,16)
            base = bytes.fromhex(d.decode()).decode('utf-16-be','ignore')
            if not base: continue
            for off in range(0, min(hi-lo+1, 65536)):
                mapping[lo+off] = chr(ord(base[0])+off) + base[1:]
    return mapping

def font_map(objs, num):
    body = objs.get(num, b'')
    m = re.search(rb'/ToUnicode\s+(\d+)\s+\d+\s+R', body)
    if m:
        t = objs.get(int(m.group(1)))
        if t is not None:
            raw, _ = get_stream(t)
            if raw: return parse_tounicode(raw), (b'/Type0' in body)
    return {}, (b'/Type0' in body)

def decode(raw, cmap, two):
    out = []
    if two:
        for i in range(0, len(raw)-1, 2):
            out.append(cmap.get((raw[i]<<8)|raw[i+1], ''))
    else:
        for ch in raw:
            out.append(cmap.get(ch, chr(ch) if 32 <= ch < 127 else ''))
    return ''.join(out)

def unescape(s):
    res = bytearray(); i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5c and i+1 < len(s):
            n = s[i+1]
            mp = {0x6e:10,0x72:13,0x74:9,0x62:8,0x66:12,0x28:40,0x29:41,0x5c:92}
            if n in mp: res.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                m = re.match(rb'[0-7]{1,3}', s[i+1:i+4])
                res.append(int(m.group(0),8) & 0xFF); i += 1+len(m.group(0)); continue
            i += 2; continue
        res.append(c); i += 1
    return bytes(res)

def tokenize(content):
    """Yield (operands, operator) tuples."""
    i = 0; n = len(content); ops = []
    while i < n:
        c = content[i:i+1]
        if c in b' \t\r\n': i += 1; continue
        if c == b'%':
            j = content.find(b'\n', i); i = n if j < 0 else j+1; continue
        if c == b'(':
            depth = 1; j = i+1
            while j < n and depth:
                if content[j:j+1] == b'\\': j += 2; continue
                if content[j:j+1] == b'(': depth += 1
                elif content[j:j+1] == b')': depth -= 1
                j += 1
            ops.append(('str', unescape(content[i+1:j-1]))); i = j; continue
        if c == b'<' and content[i:i+2] != b'<<':
            j = content.find(b'>', i)
            if j < 0: break
            h = re.sub(rb'[^0-9A-Fa-f]', b'', content[i+1:j])
            if len(h) % 2: h += b'0'
            ops.append(('str', bytes.fromhex(h.decode()))); i = j+1; continue
        if content[i:i+2] == b'<<': i += 2; continue
        if content[i:i+2] == b'>>': i += 2; continue
        if c == b'[': ops.append(('[', None)); i += 1; continue
        if c == b']': ops.append((']', None)); i += 1; continue
        m = re.match(rb'/[^\s/\[\]<>()]+', content[i:])
        if m: ops.append(('name', m.group(0)[1:].decode('latin1'))); i += len(m.group(0)); continue
        m = re.match(rb'[-+]?[0-9]*\.?[0-9]+', content[i:])
        if m: ops.append(('num', float(m.group(0)))); i += len(m.group(0)); continue
        m = re.match(rb'[A-Za-z\'"*]+', content[i:])
        if m:
            op = m.group(0); i += len(op)
            yield ops, op; ops = []; continue
        i += 1
    if ops: yield ops, b''

def extract(content, fonts):
    lines = []; cur = []; curfont = ({}, False)
    x = y = 0.0; last_y = None; leading = 0.0
    def flush(force=False):
        if cur:
            lines.append(''.join(cur))
            cur.clear()
    for operands, op in tokenize(content):
        if op == b'Tf':
            names = [v for k, v in operands if k == 'name']
            if names: curfont = fonts.get(names[-1], ({}, False))
        elif op == b'Tm':
            nums = [v for k, v in operands if k == 'num']
            if len(nums) >= 6: x, y = nums[4], nums[5]
            if last_y is not None and abs(y - last_y) > 2: flush()
            last_y = y
        elif op in (b'Td', b'TD'):
            nums = [v for k, v in operands if k == 'num']
            if len(nums) >= 2:
                x += nums[-2]; y += nums[-1]
                if op == b'TD': leading = -nums[-1]
                if last_y is not None and abs(y - last_y) > 2: flush()
                last_y = y
        elif op == b'TL':
            nums = [v for k, v in operands if k == 'num']
            if nums: leading = nums[-1]
        elif op == b'T*':
            y -= leading
            if last_y is not None and abs(y - last_y) > 2: flush()
            last_y = y
        elif op == b'Tj':
            for k, v in operands:
                if k == 'str': cur.append(decode(v, curfont[0], curfont[1]))
        elif op in (b"'", b'"'):
            flush(); y -= leading; last_y = y
            for k, v in operands:
                if k == 'str': cur.append(decode(v, curfont[0], curfont[1]))
        elif op == b'TJ':
            for k, v in operands:
                if k == 'str': cur.append(decode(v, curfont[0], curfont[1]))
        elif op == b'ET':
            flush()
    flush()
    return '\n'.join(lines)

def main(path, outpath):
    data = open(path, 'rb').read()
    objs = load_objects(data)
    pages = [n for n, b in objs.items() if re.search(rb'/Type\s*/Page[^s]', b[:800])]
    pages.sort()
    chunks = []; report = []
    for idx, pnum in enumerate(pages, 1):
        pbody = objs[pnum]
        res = resolve(objs, pbody, '/Resources')
        fonts = {}
        if res:
            fdict = dict_value(res, '/Font')
            if fdict:
                for name, onum in re.findall(rb'/([^\s/\[\]<>]+)\s+(\d+)\s+\d+\s+R', fdict):
                    fonts[name.decode('latin1')] = font_map(objs, int(onum))
        content = b''
        for cn in refs_in(pbody, '/Contents'):
            raw, _ = get_stream(objs.get(cn, b''))
            if raw: content += raw + b'\n'
        txt = extract(content, fonts)
        chunks.append('\n===== PAGE %d =====\n%s' % (idx, txt))
        report.append('page %d obj %d fonts=%s chars=%d' % (idx, pnum, list(fonts), len(txt)))
    io.open(outpath, 'w', encoding='utf-8').write('\n'.join(chunks))
    print('\n'.join(report))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
