import zipfile, re, sys, xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'

path = sys.argv[1]
z = zipfile.ZipFile(path)

# shared strings
shared = []
if 'xl/sharedStrings.xml' in z.namelist():
    root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in root.findall('m:si', NS):
        txt = ''.join(t.text or '' for t in si.iter('{%s}t' % NS['m']))
        shared.append(txt)

# workbook sheets
wb = ET.fromstring(z.read('xl/workbook.xml'))
rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
relmap = {rel.get('Id'): rel.get('Target') for rel in rels.findall('{%s}Relationship' % PKG)}

sheets = []
for sh in wb.find('m:sheets', NS):
    name = sh.get('name')
    state = sh.get('state') or 'visible'
    rid = sh.get('{%s}id' % NS['r'])
    target = relmap.get(rid, '')
    if target.startswith('/'):
        target = target.lstrip('/')
    elif not target.startswith('xl/'):
        target = 'xl/' + target
    sheets.append((name, state, target))

print('FILE:', path)
print('SHEETS:')
for i, (n, s, t) in enumerate(sheets, 1):
    print('  %d. name=%r state=%s part=%s' % (i, n, s, t))

def colnum(ref):
    m = re.match(r'([A-Z]+)(\d+)', ref)
    letters, row = m.group(1), int(m.group(2))
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return letters, row

def dump(sheet_part, want_rows, label):
    print('\n===== %s (%s) =====' % (label, sheet_part))
    data = z.read(sheet_part)
    root = ET.fromstring(data)
    dim = root.find('m:dimension', NS)
    if dim is not None:
        print('dimension:', dim.get('ref'))
    sd = root.find('m:sheetData', NS)
    if sd is None:
        print('(no sheetData)')
        return
    for row in sd.findall('m:row', NS):
        rnum = int(row.get('r'))
        if rnum not in want_rows:
            continue
        cells = []
        for c in row.findall('m:c', NS):
            ref = c.get('r')
            t = c.get('t')
            v = c.find('m:v', NS)
            isv = c.find('m:is', NS)
            val = None
            if t == 's' and v is not None:
                idx = int(v.text)
                val = shared[idx] if idx < len(shared) else '<BADIDX>'
            elif t == 'inlineStr' and isv is not None:
                val = ''.join(x.text or '' for x in isv.iter('{%s}t' % NS['m']))
            elif v is not None:
                val = v.text
            f = c.find('m:f', NS)
            if f is not None and f.text:
                val = ('=%s' % f.text) + ((' [cached:%s]' % val) if val is not None else '')
            if val is None or str(val).strip() == '':
                continue
            cells.append('%s=%r' % (colnum(ref)[0], val))
        print('ROW %d:' % rnum)
        for cell in cells:
            print('   ', cell)

targets = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [1, 2, 3, 15, 16, 17, 64, 65, 66]
for name, state, part in sheets:
    try:
        dump(part, set(targets), 'sheet %r state=%s' % (name, state))
    except KeyError:
        print('MISSING PART', part)
