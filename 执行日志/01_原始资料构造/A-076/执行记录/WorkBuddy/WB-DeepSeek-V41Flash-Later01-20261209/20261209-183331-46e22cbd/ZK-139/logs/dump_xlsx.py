import zipfile, re, sys, xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

path = sys.argv[1]
target = sys.argv[2] if len(sys.argv) > 2 else None

z = zipfile.ZipFile(path)
wb = ET.fromstring(z.read('xl/workbook.xml'))
rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
relmap = {r.get('Id'): r.get('Target') for r in rels}

sheets = []
for s in wb.find('m:sheets', NS):
    rid = s.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
    tgt = relmap[rid]
    if not tgt.startswith('xl/'):
        tgt = 'xl/' + tgt.lstrip('/')
    sheets.append((s.get('name'), tgt))

if target is None:
    for n, t in sheets:
        print(n, '->', t)
    sys.exit(0)

tgt = dict(sheets)[target]

# shared strings
sst = []
if 'xl/sharedStrings.xml' in z.namelist():
    root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in root:
        txt = ''.join(t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
        sst.append(txt)

def colnum(ref):
    m = re.match(r'([A-Z]+)(\d+)', ref)
    c = 0
    for ch in m.group(1):
        c = c * 26 + (ord(ch) - 64)
    return c, int(m.group(2))

root = ET.fromstring(z.read(tgt))
data = {}
maxr = maxc = 0
for row in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
    for c in row:
        ref = c.get('r')
        if not ref:
            continue
        cn, rn = colnum(ref)
        t = c.get('t')
        v = c.find('m:v', NS)
        isnode = c.find('m:is', NS)
        val = None
        if t == 's' and v is not None:
            val = sst[int(v.text)]
        elif t == 'inlineStr' and isnode is not None:
            val = ''.join(x.text or '' for x in isnode.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
        elif v is not None:
            val = v.text
        if val is not None and str(val).strip() != '':
            data[(rn, cn)] = str(val).strip()
            maxr = max(maxr, rn); maxc = max(maxc, cn)

print('SHEET:', target, 'dims rows=%d cols=%d cells=%d' % (maxr, maxc, len(data)))
for rn in range(1, maxr + 1):
    cells = [(cn, data[(rn, cn)]) for cn in range(1, maxc + 1) if (rn, cn) in data]
    if cells:
        print('R%d| ' % rn + ' || '.join('%s=%s' % (chr(64 + cn) if cn <= 26 else 'C%d' % cn, v) for cn, v in cells))
