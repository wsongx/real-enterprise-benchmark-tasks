import sys, zipfile, re
from xml.etree import ElementTree as ET

NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RNS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'

def shared_strings(z):
    try:
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    except KeyError:
        return []
    out = []
    for si in root.findall(NS + 'si'):
        texts = [t.text or '' for t in si.iter(NS + 't')]
        out.append(''.join(texts))
    return out

def sheet_names(z):
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    relmap = {r.get('Id'): r.get('Target') for r in rels}
    res = []
    for sh in wb.find(NS + 'sheets'):
        rid = sh.get(RNS + 'id')
        tgt = relmap.get(rid, '')
        if not tgt.startswith('xl/'):
            tgt = 'xl/' + tgt.lstrip('/')
        res.append((sh.get('name'), tgt, sh.get('state', 'visible')))
    return res

def dump(path, max_rows=200):
    z = zipfile.ZipFile(path)
    ss = shared_strings(z)
    for name, target, state in sheet_names(z):
        print('=== SHEET:', name, '| state:', state, '| part:', target)
        root = ET.fromstring(z.read(target))
        merges = [m.get('ref') for m in root.iter(NS + 'mergeCell')]
        if merges:
            print('  merges:', merges[:40], ('... total %d' % len(merges)))
        rows = root.find(NS + 'sheetData')
        n = 0
        for r in rows.findall(NS + 'row'):
            n += 1
            if n > max_rows:
                print('  ... truncated at', max_rows)
                break
            cells = []
            for c in r.findall(NS + 'c'):
                v = c.find(NS + 'v')
                t = c.get('t')
                if t == 'inlineStr':
                    isn = c.find(NS + 'is')
                    val = ''.join(x.text or '' for x in isn.iter(NS + 't')) if isn is not None else ''
                elif v is None:
                    continue
                elif t == 's':
                    val = ss[int(v.text)]
                else:
                    val = v.text
                f = c.find(NS + 'f')
                if f is not None and f.text:
                    val = '%s  [=%s]' % (val, f.text)
                if val not in (None, ''):
                    cells.append('%s=%s' % (c.get('r'), val))
            if cells:
                print('  ', ' | '.join(cells))

if __name__ == '__main__':
    dump(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 200)
