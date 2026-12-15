# -*- coding: utf-8 -*-
"""只读渲染 PDF 指定页为 PNG，用于核对封面版本。"""
import sys, os
import fitz

src, outdir, pages = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(outdir, exist_ok=True)
doc = fitz.open(src)
for p in [int(x) for x in pages.split(",")]:
    page = doc[p - 1]
    pix = page.get_pixmap(dpi=150)
    path = os.path.join(outdir, "page-%04d.png" % p)
    pix.save(path)
    print(path)
