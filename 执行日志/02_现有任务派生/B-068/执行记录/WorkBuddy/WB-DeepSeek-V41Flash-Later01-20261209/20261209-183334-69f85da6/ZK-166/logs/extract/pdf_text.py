import re, sys, zlib

def load_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', data):
        num = int(m.group(1))
        start = m.end()
        e = data.find(b'endobj', start)
        if e < 0:
            continue
        body = data[start:e]
        s = body.find(b'stream')
        if s >= 0:
            d = body[:s]
            rest = body[s + 6:]
            if rest.startswith(b'\r\n'):
                rest = rest[2:]
            elif rest[:1] in (b'\n', b'\r'):
                rest = rest[1:]
            es = rest.rfind(b'endstream')
            if es >= 0:
                rest = rest[:es]
            objs[num] = (d, rest)
        else:
            objs[num] = (body, None)
    return objs

def decode_stream(dct, stream):
    if stream is None:
        return None
    if b'/FlateDecode' in dct:
        try:
            return zlib.decompress(stream)
        except Exception:
            try:
                return zlib.decompressobj().decompress(stream)
            except Exception:
                return None
    return stream

def parse_cmap(txt):
    cmap = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            cmap[int(a, 16)] = bytes.fromhex(b.decode()).decode('utf-16-be', 'ignore')
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        blk = m.group(1)
        for a, b, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo, hi, base = int(a, 16), int(b, 16), int(c, 16)
            for i in range(hi - lo + 1):
                try:
                    cmap[lo + i] = chr(base + i)
                except Exception:
                    pass
        for a, b, arr in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]', blk, re.S):
            lo = int(a, 16)
            for i, it in enumerate(re.findall(rb'<([0-9A-Fa-f]+)>', arr)):
                cmap[lo + i] = bytes.fromhex(it.decode()).decode('utf-16-be', 'ignore')
    return cmap

def ref(dct, key):
    m = re.search(key + rb'\s+(\d+)\s+0\s+R', dct)
    return int(m.group(1)) if m else None

TOKEN = re.compile(rb'''
    (?P<str>\((?:\\.|[^\\()])*\))
  | (?P<hex><[0-9A-Fa-f\s]*>)
  | (?P<arr>\[)
  | (?P<arrend>\])
  | (?P<name>/[A-Za-z0-9#_.+-]*)
  | (?P<num>-?\d*\.?\d+)
  | (?P<op>[A-Za-z'"*][A-Za-z0-9'"*]*)
''', re.X | re.S)

def unescape(s):
    out = bytearray(); i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5C and i + 1 < len(s):
            n = s[i + 1]
            mp = {0x6E: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12, 0x28: 40, 0x29: 41, 0x5C: 92}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                j = i + 1; o = b''
                while j < len(s) and len(o) < 3 and 0x30 <= s[j] <= 0x37:
                    o += s[j:j+1]; j += 1
                out.append(int(o, 8) & 0xFF); i = j; continue
            out.append(n); i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def main(pdf, out):
    data = open(pdf, 'rb').read()
    objs = load_objects(data)
    page_nums = []
    root = None
    for num, (dct, _) in objs.items():
        if re.search(rb'/Type\s*/Catalog', dct):
            root = num
    def walk(n, acc):
        dct = objs.get(n, (b'', None))[0]
        if re.search(rb'/Type\s*/Pages\b', dct):
            kids = re.search(rb'/Kids\s*\[(.*?)\]', dct, re.S)
            if kids:
                for k in re.findall(rb'(\d+)\s+0\s+R', kids.group(1)):
                    walk(int(k), acc)
        elif re.search(rb'/Type\s*/Page\b', dct):
            acc.append(n)
    if root:
        r = ref(objs[root][0], rb'/Pages')
        if r:
            walk(r, page_nums)
    if not page_nums:
        page_nums = sorted(n for n, (d, _) in objs.items() if re.search(rb'/Type\s*/Page\b', d))

    font_cache = {}
    def font_cmap(fnum):
        if fnum in font_cache:
            return font_cache[fnum]
        dct, _ = objs.get(fnum, (b'', None))
        two = b'/Type0' in dct
        cm = {}
        tu = ref(dct, rb'/ToUnicode')
        if tu and tu in objs:
            s = decode_stream(*objs[tu])
            if s:
                cm = parse_cmap(s)
        font_cache[fnum] = (two, cm)
        return font_cache[fnum]

    def page_fonts(pdict):
        fonts = {}
        r = ref(pdict, rb'/Resources')
        res = objs.get(r, (pdict, None))[0] if r else pdict
        fm = re.search(rb'/Font\s*<<(.*?)>>', res, re.S)
        if fm:
            for name, n in re.findall(rb'/([A-Za-z0-9#_.+-]+)\s+(\d+)\s+0\s+R', fm.group(1)):
                fonts[name] = int(n)
        else:
            fr = ref(res, rb'/Font')
            if fr and fr in objs:
                for name, n in re.findall(rb'/([A-Za-z0-9#_.+-]+)\s+(\d+)\s+0\s+R', objs[fr][0]):
                    fonts[name] = int(n)
        return fonts

    def dec(raw, two, cm):
        codes = [int.from_bytes(raw[i:i+2], 'big') for i in range(0, len(raw)-1, 2)] if two else list(raw)
        return ''.join(cm.get(c, '') for c in codes)

    pages_out = []
    for pn in page_nums:
        pdict, _ = objs[pn]
        fonts = page_fonts(pdict)
        cs = []
        m1 = re.search(rb'/Contents\s+(\d+)\s+0\s+R', pdict)
        if m1:
            cs = [int(m1.group(1))]
        else:
            m2 = re.search(rb'/Contents\s*\[(.*?)\]', pdict, re.S)
            if m2:
                cs = [int(x) for x in re.findall(rb'(\d+)\s+0\s+R', m2.group(1))]
        buf = b''
        for c in cs:
            if c in objs:
                s = decode_stream(*objs[c])
                if s:
                    buf += s + b'\n'

        items = []      # (y, x, text)
        stack = []
        font = (False, {})
        tm = [1, 0, 0, 1, 0, 0]
        tlm = [1, 0, 0, 1, 0, 0]
        leading = 0.0
        arr = None
        for m in TOKEN.finditer(buf):
            if m.group('arr'):
                arr = []; continue
            if m.group('arrend'):
                stack.append(('arr', arr)); arr = None; continue
            if m.group('str') is not None:
                v = ('str', unescape(m.group('str')[1:-1]))
            elif m.group('hex') is not None:
                v = ('hex', bytes.fromhex(re.sub(rb'\s', b'', m.group('hex')[1:-1]).decode() or ''))
            elif m.group('num') is not None:
                v = ('num', float(m.group('num')))
            elif m.group('name') is not None:
                v = ('name', m.group('name')[1:])
            else:
                op = m.group('op')
                if op == b'Tf':
                    if len(stack) >= 2 and stack[-2][0] == 'name':
                        fn = fonts.get(stack[-2][1])
                        font = font_cmap(fn) if fn else (False, {})
                elif op in (b'Td', b'TD'):
                    nums = [x[1] for x in stack if x[0] == 'num'][-2:]
                    if len(nums) == 2:
                        tx, ty = nums
                        tlm = [tlm[0], tlm[1], tlm[2], tlm[3], tlm[4] + tx*tlm[0] + ty*tlm[2], tlm[5] + tx*tlm[1] + ty*tlm[3]]
                        tm = list(tlm)
                        if op == b'TD':
                            leading = -ty
                elif op == b'Tm':
                    nums = [x[1] for x in stack if x[0] == 'num'][-6:]
                    if len(nums) == 6:
                        tlm = list(nums); tm = list(nums)
                elif op == b'T*':
                    tlm = [tlm[0], tlm[1], tlm[2], tlm[3], tlm[4], tlm[5] - leading]
                    tm = list(tlm)
                elif op == b'TL':
                    nums = [x[1] for x in stack if x[0] == 'num']
                    if nums: leading = nums[-1]
                elif op == b'BT':
                    tm = [1, 0, 0, 1, 0, 0]; tlm = list(tm)
                elif op == b'Tj':
                    if stack and stack[-1][0] in ('str', 'hex'):
                        k, raw = stack[-1]
                        items.append((round(tm[5], 1), round(tm[4], 1), dec(raw, *font)))
                elif op == b'TJ':
                    if stack and stack[-1][0] == 'arr':
                        for k, raw in stack[-1][1]:
                            if k in ('str', 'hex'):
                                items.append((round(tm[5], 1), round(tm[4], 1), dec(raw, *font)))
                            elif k == 'num' and raw < -180:
                                items.append((round(tm[5], 1), round(tm[4], 1), ' '))
                elif op == b"'":
                    tlm = [tlm[0], tlm[1], tlm[2], tlm[3], tlm[4], tlm[5] - leading]
                    tm = list(tlm)
                    if stack and stack[-1][0] in ('str', 'hex'):
                        items.append((round(tm[5], 1), round(tm[4], 1), dec(stack[-1][1], *font)))
                stack = []
                continue
            stack.append(v)

        # group by y
        lines = {}
        for y, x, t in items:
            if not t.strip():
                continue
            key = min((k for k in lines if abs(k - y) <= 4), default=y)
            lines.setdefault(key, []).append((x, t))
        ordered = sorted(lines.items(), key=lambda kv: kv[0])
        txt = '\n'.join(''.join(t for _, t in sorted(v, key=lambda p: p[0])) for _, v in ordered)
        pages_out.append('===== PAGE %d =====\n%s' % (len(pages_out)+1, txt))

    open(out, 'w', encoding='utf-8').write('\n\n'.join(pages_out))
    print('pages:', len(pages_out), 'chars:', sum(len(p) for p in pages_out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
