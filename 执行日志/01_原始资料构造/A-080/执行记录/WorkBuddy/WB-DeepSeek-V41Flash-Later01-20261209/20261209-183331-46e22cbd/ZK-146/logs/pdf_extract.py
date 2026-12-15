"""Minimal read-only PDF text extractor (pure stdlib) for evidence capture.

Handles: classic xref PDFs with FlateDecode content streams, Type0/Identity-H
fonts with /ToUnicode CMaps. Writes extracted text next to this script.
No modification of the source PDF.
"""
import re
import sys
import zlib
from pathlib import Path

def load_objects(data: bytes):
    objs = {}
    for m in re.finditer(rb'(?m)^(\d+)\s+(\d+)\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        end = data.find(b'endobj', start)
        if end < 0:
            continue
        body = data[start:end]
        objs[num] = body
    return objs

def get_stream(body: bytes):
    m = re.search(rb'stream\r?\n', body)
    if not m:
        return None
    raw = body[m.end():]
    e = raw.rfind(b'endstream')
    if e >= 0:
        raw = raw[:e]
    raw = raw.rstrip(b'\r\n')
    try:
        return zlib.decompress(raw)
    except Exception:
        return raw

def parse_tounicode(cmap: bytes):
    mapping = {}
    for block in re.findall(rb'beginbfchar(.*?)endbfchar', cmap, re.S):
        for src, dst in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', block):
            code = int(src, 16)
            text = bytes.fromhex(dst.decode()).decode('utf-16-be', 'ignore')
            mapping[code] = text
    for block in re.findall(rb'beginbfrange(.*?)endbfrange', cmap, re.S):
        for lo, hi, dst in re.findall(
                rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', block):
            lo_i, hi_i = int(lo, 16), int(hi, 16)
            base = bytes.fromhex(dst.decode()).decode('utf-16-be', 'ignore')
            for off, code in enumerate(range(lo_i, min(hi_i, lo_i + 65535) + 1)):
                if base:
                    mapping[code] = chr(ord(base[0]) + off) + base[1:]
    return mapping

def resolve(objs, body, key):
    m = re.search(key + rb'\s+(\d+)\s+\d+\s+R', body)
    if not m:
        return None
    return objs.get(int(m.group(1)))

def page_fonts(objs, page_body):
    fonts = {}
    res = page_body
    m = re.search(rb'/Resources\s+(\d+)\s+\d+\s+R', page_body)
    if m:
        res = objs.get(int(m.group(1)), page_body)
    fm = re.search(rb'/Font\s*<<(.*?)>>', res, re.S)
    if not fm:
        m2 = re.search(rb'/Font\s+(\d+)\s+\d+\s+R', res)
        if m2:
            fm = re.search(rb'<<(.*?)>>', objs.get(int(m2.group(1)), b''), re.S)
    if not fm:
        return fonts
    for name, num in re.findall(rb'/([A-Za-z0-9]+)\s+(\d+)\s+\d+\s+R', fm.group(1)):
        fobj = objs.get(int(num), b'')
        tu = resolve(objs, fobj, rb'/ToUnicode')
        if tu:
            stream = get_stream(tu)
            if stream:
                fonts[name.decode()] = parse_tounicode(stream)
    return fonts

def unescape(s: bytes):
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i:i + 1]
        if c == b'\\' and i + 1 < len(s):
            n = s[i + 1:i + 2]
            table = {b'n': b'\n', b'r': b'\r', b't': b'\t', b'(': b'(', b')': b')', b'\\': b'\\'}
            if n in table:
                out += table[n]
                i += 2
                continue
            if n.isdigit():
                j = i + 1
                oct_digits = b''
                while j < len(s) and len(oct_digits) < 3 and s[j:j + 1].isdigit():
                    oct_digits += s[j:j + 1]
                    j += 1
                out.append(int(oct_digits, 8) & 0xFF)
                i = j
                continue
            i += 1
            continue
        out += c
        i += 1
    return bytes(out)

def decode_hex(h: bytes, cmap):
    h = re.sub(rb'\s', b'', h)
    if len(h) % 2:
        h += b'0'
    raw = bytes.fromhex(h.decode())
    text = []
    for i in range(0, len(raw) - 1, 2):
        code = (raw[i] << 8) | raw[i + 1]
        text.append(cmap.get(code, ''))
    return ''.join(text)

def decode_literal(b: bytes, cmap):
    raw = unescape(b)
    text = []
    for i in range(0, len(raw) - 1, 2):
        code = (raw[i] << 8) | raw[i + 1]
        text.append(cmap.get(code, ''))
    return ''.join(text)

TOKEN = re.compile(
    rb'/([A-Za-z0-9]+)\s+[\d.]+\s+Tf|\((?:[^()\\]|\\.)*\)\s*Tj|<([0-9A-Fa-f\s]+)>\s*Tj|'
    rb'\[(.*?)\]\s*TJ|(T\*|TD|Td|ET|BT)', re.S)

def extract_page(content: bytes, fonts):
    out = []
    cur = {}
    for m in TOKEN.finditer(content):
        if m.group(1):
            name = m.group(1).decode()
            cur = fonts.get(name, {})
        elif m.group(0).lstrip().startswith(b'<') and m.group(2):
            out.append(decode_hex(m.group(2), cur))
        elif m.group(0).lstrip().startswith(b'('):
            lit = m.group(0)[:m.group(0).rfind(b')') + 1][1:-1]
            out.append(decode_literal(lit, cur))
        elif m.group(3) is not None:
            arr = m.group(3)
            for tok in re.finditer(rb'<([0-9A-Fa-f\s]+)>|\((?:[^()\\]|\\.)*\)|(-?[\d.]+)', arr):
                if tok.group(1):
                    out.append(decode_hex(tok.group(1), cur))
                elif tok.group(0).startswith(b'('):
                    out.append(decode_literal(tok.group(0)[1:-1], cur))
                elif tok.group(2):
                    try:
                        if float(tok.group(2)) < -180:
                            out.append(' ')
                    except ValueError:
                        pass
        elif m.group(4) in (b'T*', b'TD', b'Td', b'ET'):
            out.append('\n')
    return ''.join(out)

def main(pdf_path, out_path):
    data = Path(pdf_path).read_bytes()
    objs = load_objects(data)
    pages = [num for num, body in objs.items()
             if re.search(rb'/Type\s*/Page\b', body) and not re.search(rb'/Type\s*/Pages\b', body)]
    pages.sort()
    chunks = []
    for idx, num in enumerate(pages, 1):
        body = objs[num]
        fonts = page_fonts(objs, body)
        content = b''
        cm = re.search(rb'/Contents\s+(\d+)\s+\d+\s+R', body)
        if cm:
            content = get_stream(objs.get(int(cm.group(1)), b'')) or b''
        else:
            cm = re.search(rb'/Contents\s*\[(.*?)\]', body, re.S)
            if cm:
                for ref in re.findall(rb'(\d+)\s+\d+\s+R', cm.group(1)):
                    content += (get_stream(objs.get(int(ref), b'')) or b'') + b'\n'
        text = extract_page(content, fonts)
        chunks.append(f'\n===== page {idx} (obj {num}) =====\n' + text)
    Path(out_path).write_text('\n'.join(chunks), encoding='utf-8')
    print(f'pages={len(pages)} chars={sum(len(c) for c in chunks)} out={out_path}')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
