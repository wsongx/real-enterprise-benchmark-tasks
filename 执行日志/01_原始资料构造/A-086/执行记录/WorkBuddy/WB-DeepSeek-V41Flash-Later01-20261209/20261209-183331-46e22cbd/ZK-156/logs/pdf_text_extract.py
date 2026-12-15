# -*- coding: utf-8 -*-
"""Minimal pure-stdlib PDF text extractor (read-only helper for ZK-156).
Parses indirect objects incl. object streams, page tree, font ToUnicode CMaps,
then walks content-stream text operators. No third-party libraries.
"""
import re
import sys
import zlib


class PDF:
    def __init__(self, path):
        self.buf = open(path, 'rb').read()
        self.objs = {}          # num -> dict bytes (str, latin-1)
        self.streams = {}       # num -> decoded bytes
        self._scan_objects()
        self._expand_objstm()

    def _scan_objects(self):
        for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj\b', self.buf):
            num = int(m.group(1))
            start = m.end()
            end = self.buf.find(b'endobj', start)
            if end < 0:
                continue
            body = self.buf[start:end]
            sm = re.search(rb'stream\r?\n', body)
            if sm:
                head = body[:sm.start()]
                raw = body[sm.end():]
                raw = re.sub(rb'\r?\n?endstream\s*$', b'', raw)
                self.objs[num] = head.decode('latin-1')
                self.streams[num] = self._decode(head.decode('latin-1'), raw)
            else:
                self.objs[num] = body.decode('latin-1')

    @staticmethod
    def _decode(head, raw):
        if 'FlateDecode' in head:
            try:
                return zlib.decompress(raw)
            except Exception:
                try:
                    return zlib.decompressobj().decompress(raw)
                except Exception:
                    return b''
        return raw

    def _expand_objstm(self):
        for num, d in list(self.objs.items()):
            if '/ObjStm' not in d:
                continue
            data = self.streams.get(num, b'')
            n = int(re.search(r'/N\s+(\d+)', d).group(1))
            first = int(re.search(r'/First\s+(\d+)', d).group(1))
            head = data[:first].split()
            pairs = [(int(head[i]), int(head[i + 1])) for i in range(0, 2 * n, 2)]
            for idx, (onum, off) in enumerate(pairs):
                end = pairs[idx + 1][1] if idx + 1 < len(pairs) else len(data) - first
                seg = data[first + off: first + end].decode('latin-1')
                if onum not in self.objs:
                    self.objs[onum] = seg

    def get(self, num):
        return self.objs.get(num, '')

    def ref(self, s, key):
        m = re.search(r'/' + key + r'\s+(\d+)\s+\d+\s+R', s)
        return int(m.group(1)) if m else None

    def pages(self):
        root = None
        for num, d in self.objs.items():
            if '/Type' in d and '/Catalog' in d:
                root = self.ref(d, 'Pages')
                break
        out = []

        def walk(n, depth=0):
            d = self.get(n)
            if '/Type' in d and '/Pages' in d:
                kids = re.search(r'/Kids\s*\[([^\]]*)\]', d)
                if kids:
                    for k in re.findall(r'(\d+)\s+\d+\s+R', kids.group(1)):
                        walk(int(k), depth + 1)
            else:
                out.append(n)

        if root:
            walk(root)
        return out

    def page_content(self, pnum):
        d = self.get(pnum)
        cm = re.search(r'/Contents\s*(\[[^\]]*\]|\d+\s+\d+\s+R)', d)
        if not cm:
            return b''
        chunk = []
        for n in re.findall(r'(\d+)\s+\d+\s+R', cm.group(1)):
            chunk.append(self.streams.get(int(n), b''))
        return b'\n'.join(chunk)

    def page_fonts(self, pnum):
        d = self.get(pnum)
        res = d
        rn = self.ref(d, 'Resources')
        if rn:
            res = self.get(rn)
        fm = re.search(r'/Font\s*<<(.*?)>>', res, re.S)
        if not fm:
            return {}
        fonts = {}
        for name, onum in re.findall(r'/([A-Za-z0-9]+)\s+(\d+)\s+\d+\s+R', fm.group(1)):
            fonts[name] = int(onum)
        return fonts

    def cmap_for_font(self, fnum):
        fd = self.get(fnum)
        tu = self.ref(fd, 'ToUnicode')
        if not tu:
            return None
        data = self.streams.get(tu, b'').decode('latin-1')
        mapping = {}
        for blk in re.findall(r'beginbfchar(.*?)endbfchar', data, re.S):
            for src, dst in re.findall(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
                mapping[int(src, 16)] = ''.join(
                    chr(int(dst[i:i + 4], 16)) for i in range(0, len(dst), 4))
        for blk in re.findall(r'beginbfrange(.*?)endbfrange', data, re.S):
            for lo, hi, dst in re.findall(
                    r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
                lo_i, hi_i = int(lo, 16), int(hi, 16)
                base = int(dst, 16)
                for i in range(lo_i, min(hi_i, lo_i + 65535) + 1):
                    mapping[i] = chr(base + (i - lo_i))
        return mapping

    def is_type0(self, fnum):
        return '/Type0' in self.get(fnum)


def unescape(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            n = s[i + 1]
            if n in 'nrtbf':
                out.append({'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', 'f': '\f'}[n])
                i += 2
            elif n.isdigit():
                oct_digits = re.match(r'[0-7]{1,3}', s[i + 1:]).group(0)
                out.append(chr(int(oct_digits, 8)))
                i += 1 + len(oct_digits)
            else:
                out.append(n)
                i += 2
        else:
            out.append(c)
            i += 1
    return ''.join(out)


TOKEN = re.compile(rb'''
    (?P<str>\((?:\\.|[^\\()])*\))
  | (?P<hex><[0-9A-Fa-f\s]*>)
  | (?P<arr>\[[^\]]*\])
  | (?P<num>-?\d*\.?\d+)
  | (?P<name>/[^\s/\[\]<>(){}]+)
  | (?P<op>[A-Za-z'"*]+)
  | (?P<other>\S)
''', re.X | re.S)


def extract(path):
    pdf = PDF(path)
    out = []
    for pno, pnum in enumerate(pdf.pages(), 1):
        content = pdf.page_content(pnum)
        fonts = pdf.page_fonts(pnum)
        cmaps = {name: pdf.cmap_for_font(onum) for name, onum in fonts.items()}
        type0 = {name: pdf.is_type0(onum) for name, onum in fonts.items()}
        cur = None
        last_name = None
        x = y = 0.0
        leading = 0.0
        nums = []
        items_stream = []   # (y, x, text) in stream order
        for m in TOKEN.finditer(content):
            kind = m.lastgroup
            tok = m.group()
            if kind == 'num':
                nums.append(float(tok))
                continue
            if kind == 'op':
                op = tok.decode('latin-1')
                if op == 'Tf':
                    cur = last_name
                    nums = []
                elif op == 'TL' and nums:
                    leading = nums[-1]
                    nums = []
                elif op == 'Tm' and len(nums) >= 6:
                    x, y = nums[-2], nums[-1]
                    nums = []
                elif op in ('Td', 'TD') and len(nums) >= 2:
                    x += nums[-2]
                    y += nums[-1]
                    if op == 'TD':
                        leading = -nums[-1]
                    nums = []
                elif op == 'T*':
                    y -= leading
                    nums = []
                elif op in ('Tj', 'TJ', "'", '"'):
                    if op in ("'", '"'):
                        y -= leading
                    nums = []
                else:
                    nums = []
                continue
            if kind == 'name' and tok.startswith(b'/'):
                last_name = tok.decode('latin-1')[1:]
                nums = []
                continue
            if kind in ('str', 'hex'):
                if kind == 'str':
                    s = unescape(m.group()[1:-1].decode('latin-1'))
                    data = s.encode('latin-1', 'ignore')
                else:
                    hx = re.sub(rb'[^0-9A-Fa-f]', b'', m.group()[1:-1])
                    if len(hx) % 2:
                        hx += b'0'
                    data = bytes.fromhex(hx.decode())
                cmap = cmaps.get(cur)
                if cmap and type0.get(cur):
                    text = ''.join(cmap.get(int.from_bytes(data[i:i + 2], 'big'), '')
                                   for i in range(0, len(data) - 1, 2))
                elif cmap:
                    text = ''.join(cmap.get(b, chr(b)) for b in data)
                else:
                    text = data.decode('cp1252', 'replace')
                if text:
                    items_stream.append((round(y, 1), x, text))
                nums = []
                continue
            nums = []
        # keep stream order (Word emits logical order); break lines on baseline drop
        out.append('\n===== PAGE %d =====' % pno)
        buf = []
        prev_y = None
        for iy, ix, text in items_stream:
            if prev_y is not None and abs(iy - prev_y) > 5:
                out.append(''.join(buf))
                buf = []
            buf.append(text)
            prev_y = iy
        if buf:
            out.append(''.join(buf))
    return '\n'.join(out)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    print(extract(sys.argv[1]))
