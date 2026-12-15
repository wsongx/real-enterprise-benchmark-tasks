# -*- coding: utf-8 -*-
"""Read-only PDF text extractor (no third-party deps).
Handles FlateDecode content streams, Identity-H CID fonts via ToUnicode CMaps.
Writes plain text per page. Does not modify the source PDF.
"""
import re, sys, zlib

def load_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        e = data.find(b'endobj', start)
        if e < 0:
            e = len(data)
        objs[num] = data[start:e]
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
    raw = body[j:k] if k > j else b''
    return raw, dic

def decode_stream(raw, dic):
    if raw is None:
        return None
    if b'FlateDecode' in dic:
        try:
            return zlib.decompress(raw)
        except Exception:
            try:
                return zlib.decompressobj().decompress(raw)
            except Exception:
                return None
    return raw

def parse_tounicode(txt):
    cmap = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for pair in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            src = int(pair.group(1), 16)
            dsthex = pair.group(2).decode()
            s = ''.join(chr(int(dsthex[i:i+4], 16)) for i in range(0, len(dsthex), 4))
            cmap[src] = s
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        body = m.group(1)
        for r in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', body):
            lo, hi = int(r.group(1), 16), int(r.group(2), 16)
            base = r.group(3).decode()
            bv = int(base, 16)
            for i in range(hi - lo + 1):
                try:
                    cmap[lo + i] = chr(bv + i)
                except Exception:
                    pass
    return cmap

def refs_in(dic, key):
    m = re.search(key.encode() + rb'\s*(\d+)\s+\d+\s+R', dic)
    return int(m.group(1)) if m else None

def dict_refs(dic, key):
    m = re.search(key.encode() + rb'\s*<<(.*?)>>', dic, re.S)
    out = {}
    if m:
        for r in re.finditer(rb'/([A-Za-z0-9_.+-]+)\s+(\d+)\s+\d+\s+R', m.group(1)):
            out[r.group(1).decode()] = int(r.group(2))
    return out

def unescape_literal(s):
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5C and i + 1 < len(s):
            n = s[i+1]
            mp = {0x6E: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                oct_digits = s[i+1:i+4]
                m = re.match(rb'[0-7]{1,3}', oct_digits)
                out.append(int(m.group(0), 8) & 0xFF); i += 1 + len(m.group(0)); continue
            if n in (0x0A, 0x0D):
                i += 2; continue
            out.append(n); i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def decode_cid(raw, cmap, two_byte=True):
    out = []
    if two_byte:
        for i in range(0, len(raw) - 1, 2):
            cid = (raw[i] << 8) | raw[i+1]
            out.append(cmap.get(cid, ''))
    else:
        for b in raw:
            out.append(cmap.get(b, chr(b)))
    return ''.join(out)

TOKEN = re.compile(rb'''
    (?P<hex><[0-9A-Fa-f\s]*>)
  | (?P<lit>\()
  | (?P<arr>[\[\]])
  | (?P<name>/[A-Za-z0-9_.+-]+)
  | (?P<num>[-+]?\d*\.?\d+)
  | (?P<op>[A-Za-z'"*]+)
''', re.X)

def parse_content(content, fontmaps, default_two_byte=True):
    """fontmaps: name -> (cmap, two_byte)"""
    res = []
    cur = (None, default_two_byte)
    i = 0
    n = len(content)
    pending = []  # last string operands
    tm_y = 0.0
    td_y = 0.0
    leading = 0.0
    last_y = None
    while i < n:
        m = TOKEN.search(content, i)
        if not m:
            break
        i = m.end()
        if m.group('hex'):
            h = re.sub(rb'[^0-9A-Fa-f]', b'', m.group('hex')[1:-1])
            if len(h) % 2:
                h += b'0'
            pending.append(('str', bytes.fromhex(h.decode())))
        elif m.group('lit'):
            # scan balanced literal string
            depth = 1
            j = m.end()
            buf = bytearray()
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
            i = j
            pending.append(('str', unescape_literal(bytes(buf))))
        elif m.group('arr'):
            pending.append(('arr', m.group('arr')))
        elif m.group('name'):
            pending.append(('name', m.group('name')[1:].decode()))
        elif m.group('num'):
            pending.append(('num', m.group('num')))
        elif m.group('op'):
            op = m.group('op').decode()
            nums = [p for k, p in pending if k == 'num']
            if op == 'Tf':
                names = [p for k, p in pending if k == 'name']
                if names:
                    fname = names[-1]
                    cur = fontmaps.get(fname, (None, default_two_byte))
            elif op == 'Tm' and len(nums) >= 6:
                tm_y = float(nums[5]); td_y = 0.0
            elif op == 'Td' and len(nums) >= 2:
                td_y += float(nums[1])
            elif op == 'TD' and len(nums) >= 2:
                leading = -float(nums[1]); td_y += float(nums[1])
            elif op == 'TL' and nums:
                leading = float(nums[-1])
            elif op == 'T*':
                td_y -= leading
            elif op == 'BT':
                tm_y = 0.0; td_y = 0.0
            elif op in ('Tj', 'TJ', "'", '"'):
                if op in ("'", '"'):
                    td_y -= leading
                y = tm_y + td_y
                if last_y is None or abs(y - last_y) > 2.0:
                    res.append('\n')
                    last_y = y
                for k, v in pending:
                    if k == 'str':
                        cmap, two = cur
                        if cmap is None:
                            res.append(decode_cid(v, {}, two) if two else v.decode('latin-1'))
                        else:
                            res.append(decode_cid(v, cmap, two))
            pending = []
    return ''.join(res)

def main(pdf_path, out_path):
    data = open(pdf_path, 'rb').read()
    objs = load_objects(data)

    # page order via page tree
    pages = []
    def walk(num, seen=None):
        if seen is None:
            seen = set()
        if num in seen or num not in objs:
            return
        seen.add(num)
        body = objs[num]
        if re.search(rb'/Type\s*/Pages', body):
            km = re.search(rb'/Kids\s*\[(.*?)\]', body, re.S)
            if km:
                for r in re.finditer(rb'(\d+)\s+\d+\s+R', km.group(1)):
                    walk(int(r.group(1)), seen)
        elif re.search(rb'/Type\s*/Page[^s]', body):
            pages.append(num)

    root = None
    for num, body in objs.items():
        if re.search(rb'/Type\s*/Catalog', body):
            root = refs_in(body, '/Pages')
            break
    if root:
        walk(root)
    if not pages:
        pages = [n for n, b in sorted(objs.items()) if re.search(rb'/Type\s*/Page[^s]', b)]

    # cache tounicode cmaps
    cmap_cache = {}
    def cmap_for(fontnum):
        if fontnum in cmap_cache:
            return cmap_cache[fontnum]
        fb = objs.get(fontnum, b'')
        tu = refs_in(fb, '/ToUnicode')
        cm = {}
        if tu and tu in objs:
            raw, dic = get_stream(objs[tu])
            dec = decode_stream(raw, dic)
            if dec:
                cm = parse_tounicode(dec)
        is_type0 = bool(re.search(rb'/Subtype\s*/Type0', fb))
        cmap_cache[fontnum] = (cm, is_type0)
        return cmap_cache[fontnum]

    out = []
    for idx, pnum in enumerate(pages, 1):
        pbody = objs[pnum]
        fres = dict_refs(pbody, '/Font')
        if not fres:
            rm = refs_in(pbody, '/Resources')
            if rm and rm in objs:
                fres = dict_refs(objs[rm], '/Font')
        fontmaps = {}
        for name, fnum in fres.items():
            cm, two = cmap_for(fnum)
            fontmaps[name] = (cm if cm else None, two)
        cm_refs = []
        cm = re.search(rb'/Contents\s*(\d+)\s+\d+\s+R', pbody)
        if cm:
            cm_refs.append(int(cm.group(1)))
        else:
            cm2 = re.search(rb'/Contents\s*\[(.*?)\]', pbody, re.S)
            if cm2:
                cm_refs = [int(x) for x in re.findall(rb'(\d+)\s+\d+\s+R', cm2.group(1))]
        chunks = []
        for c in cm_refs:
            raw, dic = get_stream(objs.get(c, b''))
            dec = decode_stream(raw, dic)
            if dec:
                chunks.append(dec)
        content = b'\n'.join(chunks)
        text = parse_content(content, fontmaps)
        out.append('===== PAGE %d =====\n%s\n' % (idx, text))

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print('pages:', len(pages), 'chars:', sum(len(t) for t in out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
