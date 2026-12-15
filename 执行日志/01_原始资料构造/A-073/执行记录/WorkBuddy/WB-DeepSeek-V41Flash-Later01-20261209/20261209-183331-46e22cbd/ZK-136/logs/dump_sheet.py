import zipfile, re, sys, xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
p = r'input/materials/8D报告案例_副本.xlsx'
target = sys.argv[1] if len(sys.argv) > 1 else 'xl/worksheets/sheet12.xml'

z = zipfile.ZipFile(p)

# shared strings
sst = []
if 'xl/sharedStrings.xml' in z.namelist():
    root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in root.findall('m:si', NS):
        sst.append(''.join(t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')))

root = ET.fromstring(z.read(target))
print('=== merged cells ===')
for mc in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}mergeCell'):
    print(mc.get('ref'))
print('=== dimension ===')
d = root.find('.//m:dimension', NS)
print(d.get('ref') if d is not None else 'n/a')
print('=== cells ===')
for row in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
    rn = row.get('r')
    for c in row:
        tag = c.tag.split('}')[-1]
        if tag != 'c':
            continue
        ref = c.get('r'); t = c.get('t')
        v = c.find('m:v', NS)
        isel = c.find('m:is', NS)
        val = ''
        if t == 's' and v is not None:
            val = sst[int(v.text)]
        elif t == 'inlineStr' and isel is not None:
            val = ''.join(x.text or '' for x in isel.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
        elif v is not None:
            val = v.text or ''
        f = c.find('m:f', NS)
        if val or f is not None:
            print(f'{ref}\t{repr(val)}\tformula={f.text if f is not None else ""}')
