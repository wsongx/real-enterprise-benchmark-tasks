# -*- coding: utf-8 -*-
import fitz
import os

base = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\input\materials\ZKHW-AI应用-管理运营\files\28e6053666_合作平台半成品采购（适用时）"
pdfs = []
for root, dirs, files in os.walk(base):
    for f in files:
        if f.lower().endswith('.pdf'):
            pdfs.append(os.path.join(root, f))

out_dir = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\logs\pdf_pages"
os.makedirs(out_dir, exist_ok=True)

for path in pdfs:
    print("=" * 80)
    print("FILE:", path)
    doc = fitz.open(path)
    print("pages:", doc.page_count)
    for i, page in enumerate(doc):
        text = page.get_text("text")
        print(f"--- page {i+1} text ---")
        print(text)
        # also dump blocks with positions
        blocks = page.get_text("blocks")
        print(f"--- page {i+1} blocks ---")
        for b in blocks:
            if b[4].strip():
                print(repr(b[4][:500]))
        # render page image for visual OCR backup
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        name = os.path.splitext(os.path.basename(path))[0]
        # sanitize
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)[:80]
        out = os.path.join(out_dir, f"{safe}_p{i+1}.png")
        pix.save(out)
        print("saved:", out)
    doc.close()
