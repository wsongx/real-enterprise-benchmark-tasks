import sys, zipfile, re
import xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def col_idx(ref):
    m = re.match(r'([A-Z]+)(\d+)', ref)
    letters, row = m.group(1), int(m.group(2))
    c = 0
    for ch in letters:
        c = c * 26 + (ord(ch) - 64)
    return c, row


def load(path):
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root.findall('m:si', NS):
            txt = ''.join(t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
            shared.append(txt)
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rmap = {r.get('Id'): r.get('Target') for r in rels}
    sheets = []
    for sh in wb.find('m:sheets', NS):
        rid = sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        target = rmap[rid]
        if not target.startswith('xl/'):
            target = 'xl/' + target.lstrip('/')
        sheets.append((sh.get('name'), target))
    out = {}
    for name, target in sheets:
        root = ET.fromstring(z.read(target))
        cells = {}
        merges = []
        for mc in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}mergeCell'):
            merges.append(mc.get('ref'))
        for c in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c'):
            ref = c.get('r')
            t = c.get('t')
            v = c.find('m:v', NS)
            isv = c.find('m:is', NS)
            val = None
            if t == 's' and v is not None:
                val = shared[int(v.text)]
            elif t == 'inlineStr' and isv is not None:
                val = ''.join(x.text or '' for x in isv.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
            elif v is not None:
                val = v.text
            if val is not None and str(val).strip() != '':
                ci, r = col_idx(ref)
                cells[(r, ci)] = str(val)
        out[name] = (cells, merges)
    return out


for path in sys.argv[1:]:
    print('=' * 20, path)
    data = load(path)
    for name, (cells, merges) in data.items():
        if not cells:
            print('  [sheet]', name, '(empty)')
            continue
        maxr = max(r for r, _ in cells)
        maxc = max(c for _, c in cells)
        print('  [sheet]', name, 'rows', maxr, 'cols', maxc)
        print('  merged:', merges)
        for r in range(1, maxr + 1):
            row = [(c, cells[(r, c)]) for c in range(1, maxc + 1) if (r, c) in cells]
            if row:
                print('   R%d:' % r, ' | '.join('%s%d=%s' % (chr(64 + c) if c <= 26 else 'C' + str(c), r, v) for c, v in row))
