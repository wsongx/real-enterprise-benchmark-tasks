import zipfile, re, sys, json
import xml.etree.ElementTree as ET

XLSX = sys.argv[1]
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

z = zipfile.ZipFile(XLSX)

# shared strings
sst = []
if 'xl/sharedStrings.xml' in z.namelist():
    root = ET.fromstring(z.read('xl/sharedStrings.xml'))
    for si in root.findall('m:si', NS):
        sst.append(''.join(t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')))

def col_to_idx(col):
    n = 0
    for ch in col:
        n = n * 26 + (ord(ch) - 64)
    return n

def idx_to_col(n):
    s = ''
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def load_sheet(path):
    root = ET.fromstring(z.read(path))
    rows = {}
    for row in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
        rnum = int(row.get('r'))
        cells = {}
        for c in row.findall('m:c', NS):
            ref = c.get('r')
            m = re.match(r'([A-Z]+)(\d+)', ref)
            col = m.group(1)
            t = c.get('t')
            f = c.find('m:f', NS)
            v = c.find('m:v', NS)
            isel = c.find('m:is', NS)
            formula = f.text if f is not None else None
            raw = v.text if v is not None else None
            if t == 's' and raw is not None:
                val = sst[int(raw)]
            elif t == 'inlineStr' and isel is not None:
                val = ''.join(x.text or '' for x in isel.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
            else:
                val = raw
            cells[col] = {'ref': ref, 't': t, 'f': formula, 'v': val, 'raw': raw}
        rows[rnum] = cells
    return rows

pf = load_sheet('xl/worksheets/sheet4.xml')
review = load_sheet('xl/worksheets/sheet3.xml')

def dump(rows, rnum, maxcol='AK'):
    cells = rows.get(rnum, {})
    out = []
    for col in sorted(cells, key=col_to_idx):
        if col_to_idx(col) > col_to_idx(maxcol):
            continue
        c = cells[col]
        out.append({'ref': c['ref'], 't': c['t'], 'formula': c['f'], 'value': c['v']})
    return out

result = {}
for r in (15, 16, 17, 65, 66, 105, 106, 107):
    result['PFMEA_row_%d' % r] = dump(pf, r)

# error cells anywhere in PFMEA
errs = []
for rnum, cells in pf.items():
    for col, c in cells.items():
        if c['t'] == 'e':
            errs.append({'ref': c['ref'], 'err': c['v'], 'formula': c['f']})
result['error_cells_count'] = len(errs)
result['error_cells_sample'] = errs[:40]
result['error_types'] = {}
for e in errs:
    result['error_types'][e['err']] = result['error_types'].get(e['err'], 0) + 1

# rows where a formula yields 0 but row looks blank (no text in row)
blank_zero = []
for rnum, cells in pf.items():
    if rnum < 16:
        continue
    has_text = False
    zero_cells = []
    for col, c in cells.items():
        if c['t'] == 's' and c['v'] and c['v'].strip():
            has_text = True
        if c['f'] and c['v'] == '0':
            zero_cells.append(c['ref'])
    if zero_cells and not has_text:
        blank_zero.append({'row': rnum, 'zero_formula_cells': zero_cells[:10]})
result['blank_rows_with_zero_formula_count'] = len(blank_zero)
result['blank_rows_sample'] = blank_zero[:10]

# review sheet dump
rev = []
for rnum in sorted(review)[:60]:
    cells = review[rnum]
    row = {col: cells[col]['v'] for col in sorted(cells, key=col_to_idx)}
    rev.append({'row': rnum, 'cells': row})
result['review_sheet_head'] = rev

print(json.dumps(result, ensure_ascii=False, indent=1))
