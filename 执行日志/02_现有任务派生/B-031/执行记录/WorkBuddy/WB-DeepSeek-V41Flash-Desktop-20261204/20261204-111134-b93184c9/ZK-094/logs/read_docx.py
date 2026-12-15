import zipfile, re, sys, xml.etree.ElementTree as ET

path = sys.argv[1]
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(path) as z:
    xml = z.read('word/document.xml').decode('utf-8')
root = ET.fromstring(xml)
body = root.find('w:body', ns)
out = []
for p in body.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
    texts = [t.text or '' for t in p.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t')]
    line = ''.join(texts).strip()
    if line:
        out.append(line)
print('\n'.join(out))
