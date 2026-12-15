# -*- coding: utf-8 -*-
"""Minimal read-only PDF text extractor (no third-party deps).
Only used to read the task material; writes nothing into the PDF.
"""
import re, sys, zlib, json

def parse_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        end = data.find(b'endobj', start)
        if end == -1:
            continue
        objs[num] = data[start:end]
    return objs

def get_stream(body):
    """Return decoded stream bytes if the object has a stream."""
    i = body.find(b'stream')
    if i == -1:
        return None, body
    dict_part = body[:i]
    j = i + len(b'stream')
    if body[j:j+2] == b'\r\n':
        j += 2
    elif body[j:j+1] in (b'\n', b'\r'):
        j += 1
    k = body.rfind(b'endstream')
    raw = body[j:k] if k != -1 else body[j:]
    if b'FlateDecode' in dict_part:
        try:
            return zlib.decompress(raw), dict_part
        except Exception:
            try:
                return zlib.decompressobj().decompress(raw), dict_part
            except Exception:
                return None, dict_part
    return raw, dict_part

def parse_tounicode(cmap_bytes):
    txt = cmap_bytes.decode('latin-1')
    mapping = {}
    for blk in re.findall(r'beginbfchar(.*?)endbfchar', txt, re.S):
        for src, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            code = int(src, 16)
            s = ''.join(chr(int(dst[i:i+4], 16)) for i in range(0, len(dst), 4))
            mapping[code] = s
    for blk in re.findall(r'beginbfrange(.*?)endbfrange', txt, re.S):
        for lo, hi, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo, hi = int(lo, 16), int(hi, 16)
            base = int(dst, 16)
            for c in range(lo, hi + 1):
                mapping[c] = chr(base + (c - lo))
    return mapping

def main(pdf_path, out_txt):
    data = open(pdf_path, 'rb').read()
    objs = parse_objects(data)

    # font object -> tounicode map
    font_maps = {}
    for num, body in objs.items():
        if b'/Type0' in body or b'/Font' in body:
            m = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', body)
            if m:
                tu = int(m.group(1))
                if tu in objs:
                    st, _ = get_stream(objs[tu])
                    if st:
                        font_maps[num] = parse_tounicode(st)

    # resource name -> font obj num, per page
    out = []
    page_nums = [n for n, b in objs.items() if re.search(rb'/Type\s*/Page[^s]', b)]
    page_nums.sort()

    def resolve_resources(page_body):
        res = {}
        m = re.search(rb'/Resources\s+(\d+)\s+0\s+R', page_body)
        rbody = objs.get(int(m.group(1)), b'') if m else page_body
        fm = re.search(rb'/Font\s*<<(.*?)>>', rbody, re.S)
        if not fm:
            fr = re.search(rb'/Font\s+(\d+)\s+0\s+R', rbody)
            if fr and int(fr.group(1)) in objs:
                fm = re.search(rb'<<(.*?)>>', objs[int(fr.group(1))], re.S)
        if fm:
            for name, num in re.findall(rb'/(\w+)\s+(\d+)\s+0\s+R', fm.group(1)):
                res[name.decode()] = int(num)
        return res

    def decode_text(raw_str, font_num):
        mapping = font_maps.get(font_num)
        if raw_str.startswith(b'<'):
            hexs = re.sub(rb'[^0-9A-Fa-f]', b'', raw_str)
            codes = [int(hexs[i:i+4], 16) for i in range(0, len(hexs) - 3, 4)]
        else:
            s = raw_str
            if s.startswith(b'('):
                s = s[1:-1]
            s = s.replace(b'\\(', b'(').replace(b'\\)', b')').replace(b'\\\\', b'\\')
            codes = list(s)
        if mapping:
            return ''.join(mapping.get(c, '') for c in codes)
        try:
            return ''.join(chr(c) for c in codes)
        except Exception:
            return ''

    for pno in page_nums:
        pbody = objs[pno]
        fonts = resolve_resources(pbody)
        # collect content streams
        chunks = []
        cm = re.search(rb'/Contents\s+(\d+)\s+0\s+R', pbody)
        if cm:
            nums = [int(cm.group(1))]
        else:
            cm2 = re.search(rb'/Contents\s*\[(.*?)\]', pbody, re.S)
            nums = [int(x) for x in re.findall(rb'(\d+)\s+0\s+R', cm2.group(1))] if cm2 else []
        for n in nums:
            st, _ = get_stream(objs.get(n, b''))
            if st:
                chunks.append(st)
        content = b'\n'.join(chunks)
        text = content.decode('latin-1')
        buf = []
        cur_font = None
        for tok in re.finditer(r'/(\w+)\s+[\d.]+\s+Tf|<([0-9A-Fa-f\s]*)>\s*Tj|\((?:[^()\\]|\\.)*\)\s*Tj|\[(.*?)\]\s*TJ|(T\*|Td|TD|ET)', text, re.S):
            if tok.group(1):
                cur_font = fonts.get(tok.group(1))
            elif tok.group(2) is not None:
                buf.append(decode_text(b'<' + tok.group(2).encode() + b'>', cur_font))
            elif tok.group(3) is not None:
                arr = tok.group(3)
                for part in re.finditer(r'<([0-9A-Fa-f\s]*)>|\((?:[^()\\]|\\.)*\)', arr, re.S):
                    if part.group(1) is not None:
                        buf.append(decode_text(b'<' + part.group(1).encode() + b'>', cur_font))
                    else:
                        buf.append(decode_text(part.group(0).encode('latin-1'), cur_font))
            elif tok.group(4):
                buf.append('\n' if tok.group(4) in ('T*', 'Td', 'TD', 'ET') else ' ')
        out.append('===== PAGE %d (obj %d) =====\n' % (page_nums.index(pno) + 1, pno) + ''.join(buf))

    txt = '\n'.join(out)
    with open(out_txt, 'w', encoding='utf-8') as f:
        f.write(txt)
    print('pages:', len(page_nums), 'chars:', len(txt), 'fonts_with_tounicode:', len(font_maps))
    print('wrote', out_txt)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
