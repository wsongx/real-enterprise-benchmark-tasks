# -*- coding: utf-8 -*-
"""只读解析 xlsx（stdlib：zipfile + ElementTree），不改动原件。"""
import sys
import zipfile
import re
import xml.etree.ElementTree as ET

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pr": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def col_index(ref):
    letters = re.match(r"([A-Z]+)", ref).group(1)
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n


def load_shared(zf):
    out = []
    try:
        data = zf.read("xl/sharedStrings.xml")
    except KeyError:
        return out
    root = ET.fromstring(data)
    for si in root.findall("m:si", NS):
        parts = [t.text or "" for t in si.iter("{%s}t" % NS["m"])]
        out.append("".join(parts))
    return out


def sheet_map(zf):
    wb = ET.fromstring(zf.read("xl/workbook.xml"))
    rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    rid2target = {}
    for rel in rels.findall("pr:Relationship", NS):
        rid2target[rel.get("Id")] = rel.get("Target")
    result = []
    for sh in wb.find("m:sheets", NS).findall("m:sheet", NS):
        name = sh.get("name")
        rid = sh.get("{%s}id" % NS["r"])
        target = rid2target.get(rid, "")
        if target.startswith("/xl/"):
            target = target[1:]
        elif not target.startswith("xl/"):
            target = "xl/" + target
        result.append((name, target, sh.get("state", "visible")))
    return result


def read_sheet(zf, path, shared, max_row=None):
    root = ET.fromstring(zf.read(path))
    rows = []
    for row in root.iter("{%s}row" % NS["m"]):
        rnum = int(row.get("r"))
        if max_row and rnum > max_row:
            break
        cells = {}
        for c in row.findall("m:c", NS):
            ref = c.get("r")
            ci = col_index(ref)
            t = c.get("t")
            v = c.find("m:v", NS)
            isel = c.find("m:is", NS)
            if t == "s" and v is not None:
                val = shared[int(v.text)]
            elif t == "inlineStr" and isel is not None:
                val = "".join(x.text or "" for x in isel.iter("{%s}t" % NS["m"]))
            elif v is not None:
                val = v.text
            else:
                val = None
            if val not in (None, ""):
                cells[ci] = val
        rows.append((rnum, cells))
    return rows


def main():
    p = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "list"
    with zipfile.ZipFile(p) as zf:
        smap = sheet_map(zf)
        if mode == "list":
            for name, target, state in smap:
                print(f"{name}\t{target}\t{state}")
            return
        shared = load_shared(zf)
        want = sys.argv[3]
        maxr = int(sys.argv[4]) if len(sys.argv) > 4 else None
        target = dict((n, t) for n, t, s in smap).get(want)
        if not target:
            print("NOT_FOUND", want)
            return
        for rnum, cells in read_sheet(zf, target, shared, maxr):
            if not cells:
                continue
            items = " | ".join(f"{k}:{cells[k]}" for k in sorted(cells))
            print(f"R{rnum}\t{items}")


if __name__ == "__main__":
    main()
