"""Minimal pure-python PDF text extractor for embedded CIDFontType2 (Identity) PDFs.

Reads object streams, page content, embedded TrueType fonts, and reverses the
font's cmap to map glyph ids back to Unicode code points.
"""
import re
import sys
import zlib


class PDF:
    def __init__(self, path):
        self.data = open(path, 'rb').read()
        self.objs = {}
        self._parse_objects()
        self._parse_objstms()

    def _parse_objects(self):
        for m in re.finditer(rb'(?<![0-9])(\d+)\s+(\d+)\s+obj\b', self.data):
            num = int(m.group(1))
            start = m.end()
            end = self.data.find(b'endobj', start)
            if end < 0:
                continue
            self.objs[num] = self.data[start:end]

    def _parse_objstms(self):
        for num, body in list(self.objs.items()):
            if b'/ObjStm' not in body:
                continue
            data = self.stream_data(num)
            if not data:
                continue
            n = int(re.search(rb'/N\s+(\d+)', body).group(1))
            first = int(re.search(rb'/First\s+(\d+)', body).group(1))
            header = data[:first].split()
            pairs = [(int(header[i]), int(header[i + 1])) for i in range(0, 2 * n, 2)]
            for idx, (objnum, off) in enumerate(pairs):
                if objnum in self.objs:
                    continue
                start = first + off
                end = first + pairs[idx + 1][1] if idx + 1 < len(pairs) else len(data)
                self.objs[objnum] = data[start:end]

    def body(self, num):
        return self.objs.get(num, b'')

    def stream_data(self, num):
        body = self.body(num)
        m = re.search(rb'stream\r?\n', body)
        if not m:
            return None
        start = m.end()
        end = body.find(b'endstream', start)
        raw = body[start:end]
        if b'/FlateDecode' in body[:m.start()]:
            try:
                return zlib.decompress(raw)
            except Exception:
                try:
                    return zlib.decompressobj().decompress(raw)
                except Exception:
                    return None
        return raw

    def resolve(self, token):
        m = re.fullmatch(rb'\s*(\d+)\s+\d+\s+R\s*', token)
        if m:
            return int(m.group(1))
        return None


def ttf_cmap_reverse(font_bytes):
    """Return {gid: codepoint} from a TrueType/OpenType font's cmap table."""
    d = font_bytes
    if d[:4] == b'ttcf':
        off = int.from_bytes(d[12:16], 'big')
    else:
        off = 0
    num_tables = int.from_bytes(d[off + 4:off + 6], 'big')
    tables = {}
    for i in range(num_tables):
        rec = off + 12 + 16 * i
        tag = d[rec:rec + 4]
        toff = int.from_bytes(d[rec + 8:rec + 12], 'big')
        tlen = int.from_bytes(d[rec + 12:rec + 16], 'big')
        tables[tag] = (toff, tlen)
    if b'cmap' not in tables:
        return {}
    cbase = tables[b'cmap'][0]
    n = int.from_bytes(d[cbase + 2:cbase + 4], 'big')
    best = None
    for i in range(n):
        rec = cbase + 4 + 8 * i
        pid = int.from_bytes(d[rec:rec + 2], 'big')
        eid = int.from_bytes(d[rec + 2:rec + 4], 'big')
        soff = int.from_bytes(d[rec + 4:rec + 8], 'big')
        sub = cbase + soff
        fmt = int.from_bytes(d[sub:sub + 2], 'big')
        score = {(3, 10): 5, (3, 1): 4, (0, 4): 3, (0, 3): 2}.get((pid, eid), 0)
        if fmt in (4, 12) and (best is None or score > best[0]):
            best = (score, sub, fmt)
    if not best:
        return {}
    _, sub, fmt = best
    rev = {}
    if fmt == 4:
        segx2 = int.from_bytes(d[sub + 6:sub + 8], 'big')
        seg = segx2 // 2
        end_base = sub + 14
        start_base = end_base + segx2 + 2
        delta_base = start_base + segx2
        range_base = delta_base + segx2
        for i in range(seg):
            endc = int.from_bytes(d[end_base + 2 * i:end_base + 2 * i + 2], 'big')
            startc = int.from_bytes(d[start_base + 2 * i:start_base + 2 * i + 2], 'big')
            delta = int.from_bytes(d[delta_base + 2 * i:delta_base + 2 * i + 2], 'big')
            ro = int.from_bytes(d[range_base + 2 * i:range_base + 2 * i + 2], 'big')
            if startc == 0xFFFF:
                continue
            for c in range(startc, min(endc, 0xFFFE) + 1):
                if ro == 0:
                    gid = (c + delta) & 0xFFFF
                else:
                    gpos = range_base + 2 * i + ro + 2 * (c - startc)
                    if gpos + 2 > len(d):
                        continue
                    gid = int.from_bytes(d[gpos:gpos + 2], 'big')
                    if gid:
                        gid = (gid + delta) & 0xFFFF
                if gid:
                    rev.setdefault(gid, c)
    else:
        ngroups = int.from_bytes(d[sub + 12:sub + 16], 'big')
        for i in range(ngroups):
            g = sub + 16 + 12 * i
            sc = int.from_bytes(d[g:g + 4], 'big')
            ec = int.from_bytes(d[g + 4:g + 8], 'big')
            sg = int.from_bytes(d[g + 8:g + 12], 'big')
            for k in range(ec - sc + 1):
                rev.setdefault(sg + k, sc + k)
    return rev


def page_objects(pdf):
    pages = []
    for num, body in pdf.objs.items():
        if re.search(rb'/Type\s*/Page\b', body):
            pages.append(num)
    return sorted(pages)


def font_map(pdf, page_body):
    """Return {resource_name: {cid: char}} for fonts used by this page."""
    fonts = {}
    m = re.search(rb'/Font\s*<<(.*?)>>', page_body, re.S)
    if not m:
        return fonts
    for fm in re.finditer(rb'/([A-Za-z0-9#]+)\s+(\d+)\s+\d+\s+R', m.group(1)):
        name = fm.group(1).decode()
        fnum = int(fm.group(2))
        fonts[name] = font_cmap(pdf, fnum)
    return fonts


def font_cmap(pdf, fnum):
    body = pdf.body(fnum)
    cmap = {}
    tu = re.search(rb'/ToUnicode\s+(\d+)\s+\d+\s+R', body)
    if tu:
        data = pdf.stream_data(int(tu.group(1)))
        if data:
            return parse_tounicode(data)
    desc = re.search(rb'/DescendantFonts\s*\[\s*(\d+)\s+\d+\s+R', body)
    if not desc:
        return cmap
    dbody = pdf.body(int(desc.group(1)))
    fd = re.search(rb'/FontDescriptor\s+(\d+)\s+\d+\s+R', dbody)
    if not fd:
        return cmap
    fdbody = pdf.body(int(fd.group(1)))
    ff = re.search(rb'/FontFile2\s+(\d+)\s+\d+\s+R', fdbody)
    if not ff:
        return cmap
    fdata = pdf.stream_data(int(ff.group(1)))
    if not fdata:
        return cmap
    return ttf_cmap_reverse(fdata)


def parse_tounicode(data):
    cmap = {}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', data, re.S):
        for pair in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            src = int(pair.group(1), 16)
            dsthex = pair.group(2).decode()
            try:
                dst = bytes.fromhex(dsthex).decode('utf-16-be', 'ignore')
            except Exception:
                dst = ''
            cmap[src] = dst
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', data, re.S):
        for r in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            lo = int(r.group(1), 16)
            hi = int(r.group(2), 16)
            dst = int(r.group(3), 16)
            for k in range(hi - lo + 1):
                try:
                    cmap[lo + k] = chr(dst + k)
                except Exception:
                    pass
    return cmap


TOKEN = re.compile(rb'\((?:\\.|[^\\()])*\)|<[0-9A-Fa-f\s]*>|\[|\]|/[^\s/\[\]<>()]+|[-+]?\d*\.?\d+|[A-Za-z\'"*]+')


def decode_content(content, fonts):
    out = []
    cur = None
    pending_name = None
    stack = []
    for m in TOKEN.finditer(content):
        tok = m.group(0)
        if tok.startswith(b'/'):
            pending_name = tok[1:].decode('latin-1')
        elif tok.startswith(b'<') and not tok.startswith(b'<<'):
            stack.append(('hex', tok[1:-1].replace(b'\n', b'').replace(b' ', b'')))
        elif tok.startswith(b'('):
            stack.append(('lit', tok[1:-1]))
        elif tok == b'Tf':
            if pending_name in fonts:
                cur = pending_name
            stack = []
        elif tok == b'TJ' or tok == b'Tj':
            for kind, val in stack:
                out.append(render(kind, val, fonts.get(cur, {})))
            stack = []
        elif tok == b'Td' or tok == b'TD' or tok == b'T*' or tok == b'ET':
            out.append('\n')
            stack = []
        elif tok == b'BT':
            stack = []
        elif tok == b"'" or tok == b'"':
            out.append('\n')
    return ''.join(out)


def render(kind, val, cmap):
    s = []
    if kind == 'hex':
        try:
            b = bytes.fromhex(val.decode('latin-1'))
        except Exception:
            return ''
        for i in range(0, len(b) - 1, 2):
            cid = (b[i] << 8) | b[i + 1]
            s.append(cmap.get(cid, ''))
    else:
        for ch in val:
            cid = ch
            s.append(cmap.get(cid, chr(cid) if 32 <= cid < 127 else ''))
    return ''.join(s)


def extract(path):
    pdf = PDF(path)
    pages = page_objects(pdf)
    texts = []
    for pnum in pages:
        body = pdf.body(pnum)
        fonts = font_map(pdf, body)
        cm = re.search(rb'/Contents\s+(\d+)\s+\d+\s+R', body)
        chunks = []
        if cm:
            data = pdf.stream_data(int(cm.group(1)))
            if data:
                chunks.append(data)
        else:
            cm2 = re.search(rb'/Contents\s*\[(.*?)\]', body, re.S)
            if cm2:
                for r in re.finditer(rb'(\d+)\s+\d+\s+R', cm2.group(1)):
                    data = pdf.stream_data(int(r.group(1)))
                    if data:
                        chunks.append(data)
        content = b'\n'.join(chunks)
        texts.append((pnum, decode_content(content, fonts)))
    return pages, texts


if __name__ == '__main__':
    pages, texts = extract(sys.argv[1])
    print('pages:', len(pages), pages)
    for pnum, t in texts:
        print(f'===== page obj {pnum} =====')
        print(t)
