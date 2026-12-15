# -*- coding: utf-8 -*-
"""Minimal PDF text extractor (FlateDecode + ToUnicode CMap) for read-only inspection."""
import re, sys, zlib

def load(path):
    return open(path, 'rb').read()

def objects(data):
    objs = {}
    for m in re.finditer(rb'(?m)^(\d+)\s+(\d+)\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        end = data.find(b'endobj', start)
        if end < 0:
            continue
        objs[num] = data[start:end]
    return objs

def get_stream(body):
    i = body.find(b'stream')
    if i < 0:
        return None, body
    dic = body[:i]
    j = i + 6
    if body[j:j+2] == b'\r\n':
        j += 2
    elif body[j:j+1] in (b'\n', b'\r'):
        j += 1
    k = body.rfind(b'endstream')
    raw = body[j:k] if k > 0 else body[j:]
    if b'FlateDecode' in dic:
        try:
            raw = zlib.decompress(raw)
        except Exception:
            try:
                raw = zlib.decompressobj().decompress(raw)
            except Exception:
                return None, dic
    return raw, dic

def parse_tounicode(data):
    cmap = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', data, re.S):
        for pair in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            src = int(pair.group(1), 16)
            dsthex = pair.group(2).decode()
            s = ''.join(chr(int(dsthex[i:i+4], 16)) for i in range(0, len(dsthex), 4))
            cmap[src] = s
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', data, re.S):
        body = m.group(1)
        for r in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', body):
            lo = int(r.group(1), 16); hi = int(r.group(2), 16)
            base = r.group(3).decode()
            b0 = int(base[:4], 16)
            for k in range(lo, hi + 1):
                cmap[k] = chr(b0 + (k - lo))
    return cmap

def resolve(objs, body, key):
    m = re.search(rb'/' + key + rb'\s+(\d+)\s+\d+\s+R', body)
    return int(m.group(1)) if m else None

def dict_slice(body, key):
    m = re.search(rb'/' + key + rb'\s*<<', body)
    if not m:
        return b''
    i = m.end() - 2
    depth = 0
    for p in range(i, len(body) - 1):
        if body[p:p+2] == b'<<':
            depth += 1
        elif body[p:p+2] == b'>>':
            depth -= 1
            if depth == 0:
                return body[i:p+2]
    return b''

def unescape(s):
    out = bytearray(); i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5c and i + 1 < len(s):
            n = s[i+1]
            mp = {0x6e: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12, 0x28: 40, 0x29: 41, 0x5c: 92}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                j = i + 1; oct_ = b''
                while j < len(s) and len(oct_) < 3 and 0x30 <= s[j] <= 0x37:
                    oct_ += bytes([s[j]]); j += 1
                out.append(int(oct_, 8) & 0xFF); i = j; continue
            i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def tokenize_text(content):
    """Yield (font_name, bytes) for each show-text op."""
    i = 0; n = len(content); cur = None
    while i < n:
        c = content[i:i+1]
        if c == b'(':
            j = i + 1; depth = 1; buf = bytearray()
            while j < n and depth > 0:
                ch = content[j:j+1]
                if ch == b'\\':
                    buf += content[j:j+2]; j += 2; continue
                if ch == b'(':
                    depth += 1
                elif ch == b')':
                    depth -= 1
                    if depth == 0:
                        j += 1; break
                buf += ch; j += 1
            s = unescape(bytes(buf))
            i = j
            # look ahead for Tj
            if re.match(rb'\s*Tj', content[i:i+8]):
                yield ('str', cur, s)
            continue
        if c == b'<':
            if content[i:i+2] == b'<<':
                i += 2; continue
            j = content.find(b'>', i)
            if j < 0:
                break
            hx = re.sub(rb'[^0-9A-Fa-f]', b'', content[i+1:j])
            if len(hx) % 2:
                hx += b'0'
            s = bytes.fromhex(hx.decode()) if hx else b''
            i = j + 1
            if re.match(rb'\s*Tj', content[i:i+8]):
                yield ('str', cur, s)
            continue
        m = re.match(rb'/([^\s/\[\]<>(){}]+)\s+[\d.]+\s+Tf', content[i:i+80])
        if m:
            cur = m.group(1).decode('latin-1')
            i += m.end(); continue
        m = re.match(rb'(TJ|Tj|\'|")', content[i:i+4])
        if m:
            i += m.end(); continue
        if c in (b'[', b']'):
            i += 1; continue
        i += 1

def main(path, outpath):
    data = load(path)
    objs = objects(data)
    # font -> cmap
    cmaps = {}
    for num, body in objs.items():
        if b'/Type' in body and b'/Font' in body:
            tu = resolve(objs, body, b'ToUnicode')
            if tu and tu in objs:
                raw, _ = get_stream(objs[tu])
                if raw:
                    cmaps[num] = parse_tounicode(raw)
    pages = []
    for num, body in objs.items():
        if re.search(rb'/Type\s*/Page[^s]', body):
            pages.append((num, body))
    pages.sort()
    chunks = []
    for pnum, body in pages:
        res = resolve(objs, body, b'Resources')
        res_body = objs.get(res, body) if res else body
        fdict = dict_slice(res_body, b'Font')
        fmap = {}
        for m in re.finditer(rb'/([^\s/\[\]<>(){}]+)\s+(\d+)\s+\d+\s+R', fdict):
            fmap[m.group(1).decode('latin-1')] = int(m.group(2))
        cont = resolve(objs, body, b'Contents')
        contents = []
        if cont and cont in objs:
            contents.append(cont)
        else:
            arr = re.search(rb'/Contents\s*\[(.*?)\]', body, re.S)
            if arr:
                contents = [int(x) for x in re.findall(rb'(\d+)\s+\d+\s+R', arr.group(1))]
        text_parts = []
        for cnum in contents:
            raw, _ = get_stream(objs.get(cnum, b''))
            if not raw:
                continue
            for kind, font, s in tokenize_text(raw):
                cm = cmaps.get(fmap.get(font, -1))
                if cm:
                    if len(s) % 2 == 0:
                        codes = [int.from_bytes(s[k:k+2], 'big') for k in range(0, len(s), 2)]
                    else:
                        codes = list(s)
                    text_parts.append(''.join(cm.get(c, '') for c in codes))
                else:
                    text_parts.append(s.decode('latin-1'))
        chunks.append('===== PAGE %d =====\n' % (len(chunks) + 1) + ''.join(text_parts))
    open(outpath, 'w', encoding='utf-8').write('\n\n'.join(chunks))
    print('pages', len(pages), 'fonts_with_cmap', len(cmaps))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
