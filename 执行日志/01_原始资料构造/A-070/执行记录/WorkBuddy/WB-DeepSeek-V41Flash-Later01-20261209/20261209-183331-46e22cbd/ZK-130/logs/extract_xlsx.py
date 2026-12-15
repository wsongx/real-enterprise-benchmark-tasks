# -*- coding: utf-8 -*-
"""Read-only xlsx inspector using stdlib only (no openpyxl available)."""
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}


def shared_strings(z):
    try:
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    except KeyError:
        return []
    out = []
    for si in root.findall('m:si', NS):
        parts = [t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')]
        out.append(''.join(parts))
    return out


def sheet_map(z):
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rid2target = {}
    for rel in rels:
        rid2target[rel.get('Id')] = rel.get('Target')
    result = []
    for sh in wb.find('m:sheets', NS):
        rid = sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        target = rid2target.get(rid, '')
        if target.startswith('/'):
            target = target[1:]
        elif not target.startswith('xl/'):
            target = 'xl/' + target
        result.append((sh.get('name'), sh.get('state', 'visible'), target))
    return result


def col_to_num(ref):
    m = re.match(r'([A-Z]+)(\d+)', ref)
    col, row = m.group(1), int(m.group(2))
    n = 0
    for ch in col:
        n = n * 26 + (ord(ch) - 64)
    return row, n, col


def dump_sheet(z, target, ss):
    root = ET.fromstring(z.read(target))
    rows = []
    for row in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
        cells = {}
        for c in row.findall('m:c', NS):
            ref = c.get('r')
            t = c.get('t')
            v = c.find('m:v', NS)
            isel = c.find('m:is', NS)
            if t == 's' and v is not None:
                val = ss[int(v.text)]
            elif t == 'inlineStr' and isel is not None:
                val = ''.join(x.text or '' for x in isel.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
            elif v is not None:
                val = v.text
            else:
                val = None
            if val not in (None, ''):
                rn, cn, cl = col_to_num(ref)
                cells[cl] = val
        if cells:
            rows.append({'row': int(row.get('r')), 'cells': cells})
    return rows


if __name__ == '__main__':
    path = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else 'list'
    with zipfile.ZipFile(path) as z:
        sheets = sheet_map(z)
        if mode == 'list':
            print(json.dumps([{'name': n, 'state': s, 'target': t} for n, s, t in sheets], ensure_ascii=False, indent=1))
        else:
            name = sys.argv[3]
            target = [t for n, s, t in sheets if n == name][0]
            ss = shared_strings(z)
            rows = dump_sheet(z, target, ss)
            out = sys.argv[4]
            with open(out, 'w', encoding='utf-8') as f:
                for r in rows:
                    f.write(json.dumps(r, ensure_ascii=False) + '\n')
            print('rows_with_content=%d -> %s' % (len(rows), out))
