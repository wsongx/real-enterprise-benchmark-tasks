import zipfile, re, sys, xml.etree.ElementTree as ET
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
path = sys.argv[1]
z = zipfile.ZipFile(path)
root = ET.fromstring(z.read('xl/worksheets/sheet4.xml'))

print('--- merged cells touching rows 16 / 64-66 ---')
mc = root.find('m:mergeCells', NS)
if mc is None:
    print('(none)')
else:
    for m in mc.findall('m:mergeCell', NS):
        ref = m.get('ref')
        nums = [int(n) for n in re.findall(r'\d+', ref)]
        if any(14 <= n <= 18 or 62 <= n <= 68 for n in nums):
            print(' ', ref)

print('\n--- header rows 11-15 (col -> value) ---')
shared = []
if 'xl/sharedStrings.xml' in z.namelist():
    sroot = ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in sroot.findall('m:si', NS):
        shared.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))

sd = root.find('m:sheetData', NS)
for row in sd.findall('m:row', NS):
    r = int(row.get('r'))
    if r not in (11, 12, 13, 14, 15):
        continue
    out = []
    for c in row.findall('m:c', NS):
        v = c.find('m:v', NS)
        if v is None:
            continue
        val = shared[int(v.text)] if c.get('t') == 's' else v.text
        if val and str(val).strip():
            out.append('%s=%s' % (re.match(r'[A-Z]+', c.get('r')).group(0), str(val).replace('\n', ' ')[:40]))
    if out:
        print('ROW %d: %s' % (r, ' | '.join(out)))

print('\n--- AF/AG/AH for rows 16, 64, 65 ---')
for row in sd.findall('m:row', NS):
    r = int(row.get('r'))
    if r not in (16, 64, 65):
        continue
    got = {}
    for c in row.findall('m:c', NS):
        col = re.match(r'[A-Z]+', c.get('r')).group(0)
        if col in ('AF', 'AG', 'AH'):
            v = c.find('m:v', NS)
            got[col] = (c.get('t'), v.text if v is not None else None)
    print('ROW %d: %s' % (r, got if got else 'AF/AG/AH 均无单元格记录（空）'))
