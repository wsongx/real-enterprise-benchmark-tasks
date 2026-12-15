"""Minimal xlsx reader (stdlib only) - dump cell text for inspection."""
import sys, zipfile, re
import xml.etree.ElementTree as ET

NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RNS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'


def shared_strings(z):
    try:
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    except KeyError:
        return []
    out = []
    for si in root.findall(NS + 'si'):
        out.append(''.join(t.text or '' for t in si.iter(NS + 't')))
    return out


def col_index(ref):
    m = re.match(r'([A-Z]+)', ref)
    n = 0
    for ch in m.group(1):
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def sheet_names(z):
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rmap = {r.get('Id'): r.get('Target') for r in rels}
    out = []
    for sh in wb.find(NS + 'sheets'):
        out.append((sh.get('name'), rmap.get(sh.get(RNS + 'id'))))
    return out


def main(path, want=None, max_rows=200, max_cols=30):
    z = zipfile.ZipFile(path)
    ss = shared_strings(z)
    for name, target in sheet_names(z):
        if want and want not in name:
            continue
        target = target.lstrip('/')
        if not target.startswith('xl/'):
            target = 'xl/' + target
        root = ET.fromstring(z.read(target))
        print('=== SHEET: %s (%s)' % (name, target))
        rows = root.iter(NS + 'row')
        for row in rows:
            r = int(row.get('r') or 0)
            if r > max_rows:
                break
            cells = []
            for c in row.findall(NS + 'c'):
                ref = c.get('r') or ''
                ci = col_index(ref)
                if ci >= max_cols:
                    continue
                t = c.get('t')
                v = c.find(NS + 'v')
                if t == 'inlineStr':
                    isn = c.find(NS + 'is')
                    val = ''.join(x.text or '' for x in isn.iter(NS + 't')) if isn is not None else ''
                elif v is None:
                    val = ''
                elif t == 's':
                    val = ss[int(v.text)]
                else:
                    val = v.text or ''
                val = (val or '').replace('\n', ' / ').strip()
                if val:
                    cells.append('%s=%s' % (ref, val))
            if cells:
                print('r%-4d | %s' % (r, ' | '.join(cells)))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
