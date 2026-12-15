import re, zlib, sys, json, os

path = sys.argv[1]
out = sys.argv[2]
data = open(path, 'rb').read()

# --- collect indirect objects ---
objs = {}
for m in re.finditer(rb'(?<![0-9])(\d+)\s+(\d+)\s+obj\b', data):
    num = int(m.group(1))
    if num in objs:
        continue
    start = m.end()
    end = data.find(b'endobj', start)
    if end < 0:
        continue
    objs[num] = data[start:end]

def get_stream(body):
    i = body.find(b'stream')
    if i < 0:
        return None, body
    head = body[:i]
    j = i + 6
    if body[j:j+2] == b'\r\n':
        j += 2
    elif body[j:j+1] in (b'\n', b'\r'):
        j += 1
    k = body.find(b'endstream', j)
    raw = body[j:k if k >= 0 else len(body)]
    if b'FlateDecode' in head:
        try:
            raw = zlib.decompress(raw)
        except Exception:
            try:
                raw = zlib.decompressobj().decompress(raw)
            except Exception:
                return None, head
    return raw, head

# --- parse ToUnicode CMaps ---
def parse_cmap(txt):
    cmap = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            src = int(a, 16)
            dsthex = b.decode()
            dst = ''.join(chr(int(dsthex[i:i+4], 16)) for i in range(0, len(dsthex), 4))
            cmap[src] = dst
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        blk = m.group(1)
        for a, b, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo, hi = int(a, 16), int(b, 16)
            base = c.decode()
            basev = int(base, 16)
            for i in range(hi - lo + 1):
                cmap[lo + i] = chr(basev + i)
        for a, b, arr in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]', blk, re.S):
            lo = int(a, 16)
            items = re.findall(rb'<([0-9A-Fa-f]+)>', arr)
            for i, it in enumerate(items):
                s = it.decode()
                cmap[lo + i] = ''.join(chr(int(s[k:k+4], 16)) for k in range(0, len(s), 4))
    return cmap

font_cache = {}
def font_cmap(fontnum):
    if fontnum in font_cache:
        return font_cache[fontnum]
    body = objs.get(fontnum, b'')
    cm = None
    if b'/ToUnicode' in body:
        mm = re.search(rb'/ToUnicode\s+(\d+)\s+\d+\s+R', body)
        if mm:
            tnum = int(mm.group(1))
            raw, _ = get_stream(objs.get(tnum, b''))
            if raw:
                cm = parse_cmap(raw)
    font_cache[fontnum] = cm
    return cm

# --- pages ---
pages = []
for num, body in objs.items():
    if re.search(rb'/Type\s*/Page\b', body):
        pages.append(num)
pages.sort()

def resolve_res_fonts(body):
    fonts = {}
    # local /Font dict
    m = re.search(rb'/Font\s*<<(.*?)>>', body, re.S)
    if m:
        for name, onum in re.findall(rb'/([A-Za-z0-9#\.\-\+_]+)\s+(\d+)\s+\d+\s+R', m.group(1)):
            fonts[name.decode()] = int(onum)
    if not fonts:
        mr = re.search(rb'/Resources\s+(\d+)\s+\d+\s+R', body)
        if mr:
            rb_ = objs.get(int(mr.group(1)), b'')
            m = re.search(rb'/Font\s*<<(.*?)>>', rb_, re.S)
            if m:
                for name, onum in re.findall(rb'/([A-Za-z0-9#\.\-\+_]+)\s+(\d+)\s+\d+\s+R', m.group(1)):
                    fonts[name.decode()] = int(onum)
            else:
                mf = re.search(rb'/Font\s+(\d+)\s+\d+\s+R', rb_)
                if mf:
                    fb = objs.get(int(mf.group(1)), b'')
                    for name, onum in re.findall(rb'/([A-Za-z0-9#\.\-\+_]+)\s+(\d+)\s+\d+\s+R', fb):
                        fonts[name.decode()] = int(onum)
    return fonts

def decode_str(s, cm):
    if cm is None:
        try:
            return s.decode('latin-1')
        except Exception:
            return ''
    res = []
    if len(s) % 2 == 0:
        for i in range(0, len(s), 2):
            code = (s[i] << 8) | s[i+1]
            res.append(cm.get(code, ''))
    else:
        for b in s:
            res.append(cm.get(b, ''))
    return ''.join(res)

def unescape(s):
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5C and i + 1 < len(s):
            n = s[i+1]
            mp = {0x6E: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12,
                  0x28: 40, 0x29: 41, 0x5C: 92}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                oct_ = s[i+1:i+4]
                k = 0
                while k < 3 and k < len(oct_) and 0x30 <= oct_[k] <= 0x37:
                    k += 1
                out.append(int(oct_[:k], 8) & 0xFF); i += 1 + k; continue
            if n in (10, 13):
                i += 2; continue
            out.append(n); i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def extract_page(pnum):
    body = objs[pnum]
    fonts = resolve_res_fonts(body)
    # contents
    cnums = []
    m = re.search(rb'/Contents\s+(\d+)\s+\d+\s+R', body)
    if m:
        cnums = [int(m.group(1))]
    else:
        m = re.search(rb'/Contents\s*\[(.*?)\]', body, re.S)
        if m:
            cnums = [int(x) for x in re.findall(rb'(\d+)\s+\d+\s+R', m.group(1))]
    chunks = []
    for cn in cnums:
        raw, _ = get_stream(objs.get(cn, b''))
        if raw:
            chunks.append(raw)
    content = b'\n'.join(chunks)
    # tokenize
    lines = []
    cur = []
    cm = None
    last_y = None
    last_x = None
    toks = re.finditer(rb'\((?:\\.|[^\\()])*\)|<[0-9A-Fa-f\s]*>|/[^\s/\[\]<>()]+|[-+]?[0-9.]+|\[|\]|[A-Za-z\'"*]+', content, re.S)
    stack = []
    for t in toks:
        s = t.group(0)
        if s.startswith(b'('):
            stack.append(('str', unescape(s[1:-1])))
        elif s.startswith(b'<') and not s.startswith(b'<<'):
            hexs = re.sub(rb'\s', b'', s[1:-1])
            if len(hexs) % 2:
                hexs += b'0'
            try:
                stack.append(('str', bytes.fromhex(hexs.decode())))
            except Exception:
                stack.append(('str', b''))
        elif s.startswith(b'/'):
            stack.append(('name', s[1:].decode('latin-1')))
        elif s == b'[':
            stack.append(('arr_start', None))
        elif s == b']':
            stack.append(('arr_end', None))
        elif re.fullmatch(rb'[-+]?[0-9.]+', s):
            stack.append(('num', s))
        else:
            op = s.decode('latin-1')
            if op == 'Tf':
                names = [x for x in stack if x[0] == 'name']
                if names:
                    fname = names[-1][1]
                    fn = fonts.get(fname)
                    cm = font_cmap(fn) if fn else None
            elif op in ('Tj', "'", '"'):
                strs = [x for x in stack if x[0] == 'str']
                if strs:
                    cur.append(decode_str(strs[-1][1], cm))
                if op in ("'", '"'):
                    if cur:
                        lines.append(''.join(cur)); cur = []
                    last_y = None; last_x = None
            elif op == 'TJ':
                parts = []
                for kind, val in stack:
                    if kind == 'str':
                        parts.append(decode_str(val, cm))
                cur.append(''.join(parts))
            elif op in ('Td', 'TD', 'Tm'):
                nums = [float(x[1]) for x in stack if x[0] == 'num']
                if op == 'Tm' and len(nums) >= 6:
                    x, y = nums[4], nums[5]
                elif len(nums) >= 2:
                    dx, dy = nums[-2], nums[-1]
                    x = (last_x + dx) if last_x is not None else dx
                    y = (last_y + dy) if last_y is not None else dy
                else:
                    x = y = None
                if y is not None:
                    newline = False
                    if last_y is not None and abs(y - last_y) > 10:
                        newline = True
                    if (x is not None and last_x is not None and x < last_x - 4
                            and last_y is not None and abs(y - last_y) <= 10):
                        newline = True
                    if newline and cur:
                        lines.append(''.join(cur)); cur = []
                    last_y = y
                if x is not None:
                    last_x = x
            elif op == 'T*':
                if cur:
                    lines.append(''.join(cur)); cur = []
                last_y = None; last_x = None
            elif op == 'BT':
                last_y = None; last_x = None
            elif op == 'ET':
                if cur:
                    lines.append(''.join(cur)); cur = []
                last_y = None; last_x = None
            stack = []
    if cur:
        lines.append(''.join(cur))
    return lines

allout = []
for idx, p in enumerate(pages, 1):
    allout.append('\n\n===== PAGE %d =====\n' % idx)
    try:
        allout.extend(extract_page(p))
    except Exception as e:
        allout.append('[EXTRACT_ERROR %s]' % e)
txt = '\n'.join(allout)
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(txt)
print('pages=%d chars=%d' % (len(pages), len(txt)))
