import sys, zipfile, re
from xml.etree import ElementTree as ET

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
    rid = s.get('{%s}id' % NS['r'])
    tgt = relmap.get(rid, '')
    if not tgt.startswith('/'):
        tgt = 'xl/' + tgt.lstrip('/')
    sheets.append((s.get('name'), tgt, s.get('state', 'visible')))

if target is None:
    for name, tgt, state in sheets:
        print('SHEET\t%s\t%s\t%s' % (name, tgt, state))
    sys.exit(0)

shared = []
if 'xl/sharedStrings.xml' in z.namelist():
    ss = ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in ss:
        shared.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))

tgt = None
for name, t, state in sheets:
    if name == target:
        tgt = t
        break
if tgt is None:
    print('NOT_FOUND', target)
    sys.exit(2)

ws = ET.fromstring(z.read(tgt))
for row in ws.iter('{%s}row' % NS['m']):
    for c in row.findall('{%s}c' % NS['m']):
        t = c.get('t')
        v = c.find('m:v', NS)
        isel = c.find('m:is', NS)
        val = None
        if t == 's' and v is not None:
            val = shared[int(v.text)]
        elif t == 'inlineStr' and isel is not None:
            val = ''.join(x.text or '' for x in isel.iter('{%s}t' % NS['m']))
        elif v is not None:
            val = v.text
        if val is None:
            continue
        val = re.sub(r'\s+', ' ', str(val)).strip()
        if not val:
            continue
        print('%s\t%s' % (c.get('r'), val))
