# -*- coding: utf-8 -*-
"""只读导出 xlsx 页签与单元格文本（stdlib，不依赖 openpyxl）。"""
import sys, zipfile, re
import xml.etree.ElementTree as ET

NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RNS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'

def col_idx(ref):
    m = re.match(r'([A-Z]+)', ref or '')
    if not m:
        return 0
    n = 0
    for ch in m.group(1):
        n = n * 26 + (ord(ch) - 64)
    return n - 1

def load(path):
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root.findall(NS + 'si'):
            shared.append(''.join(t.text or '' for t in si.iter(NS + 't')))
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rid2target = {}
    for rel in rels:
        rid2target[rel.get('Id')] = rel.get('Target')
    sheets = []
    for sh in wb.find(NS + 'sheets'):
        name = sh.get('name')
        rid = sh.get(RNS + 'id')
        target = rid2target.get(rid, '')
        if target.startswith('/'):
            target = target[1:]
        elif not target.startswith('xl/'):
            target = 'xl/' + target
        sheets.append((name, target, sh.get('state') or 'visible'))
    return z, shared, sheets

def rows_of(z, shared, target):
    root = ET.fromstring(z.read(target))
    data = root.find(NS + 'sheetData')
    out = []
    if data is None:
        return out
    for row in data.findall(NS + 'row'):
        rnum = int(row.get('r'))
        cells = {}
        for c in row.findall(NS + 'c'):
            ref = c.get('r')
            t = c.get('t')
            v = c.find(NS + 'v')
            if t == 's' and v is not None:
                val = shared[int(v.text)]
            elif t == 'inlineStr':
                isel = c.find(NS + 'is')
                val = ''.join(x.text or '' for x in isel.iter(NS + 't')) if isel is not None else ''
            else:
                val = v.text if v is not None else ''
            if val not in (None, ''):
                cells[col_idx(ref)] = val
        out.append((rnum, cells))
    return out

if __name__ == '__main__':
    path = sys.argv[1]
    want = sys.argv[2] if len(sys.argv) > 2 else None
    maxw = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    z, shared, sheets = load(path)
    for name, target, state in sheets:
        print('SHEET\t%s\t%s\t%s' % (name, state, target))
    for name, target, state in sheets:
        if want and want not in name:
            continue
        print('===== SHEET: %s =====' % name)
        for rnum, cells in rows_of(z, shared, target):
            if not cells:
                continue
            width = max(cells) + 1
            vals = [str(cells.get(i, '')) for i in range(width)]
            line = ' | '.join(vals)
            print('%d: %s' % (rnum, line[:maxw]))
