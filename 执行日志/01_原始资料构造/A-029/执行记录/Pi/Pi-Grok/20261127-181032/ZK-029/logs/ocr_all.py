# -*- coding: utf-8 -*-
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

from rapidocr_onnxruntime import RapidOCR

ocr = RapidOCR()

paths = []
# pdf rendered pages
page_dir = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\logs\pdf_pages"
for f in sorted(os.listdir(page_dir)):
    if f.lower().endswith(('.png', '.jpg', '.jpeg')):
        paths.append(os.path.join(page_dir, f))

# warehouse screenshot and inbound slip
base = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\input\materials\ZKHW-AI应用-管理运营\files\28e6053666_合作平台半成品采购（适用时）"
for root, dirs, files in os.walk(base):
    for f in files:
        if f.lower().endswith(('.png', '.jpg', '.jpeg')):
            paths.append(os.path.join(root, f))

# lark image
paths.append(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\input\materials\ZKHW-AI应用-管理运营\lark-im-resources\img_v3_0216k_dc23831c-3a33-49da-999a-d8254e2675dg.jpg")

out_path = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\logs\ocr_results.txt"
with open(out_path, "w", encoding="utf-8") as out:
    for p in paths:
        out.write("=" * 80 + "\n")
        out.write(f"FILE: {p}\n")
        print("OCR:", p)
        result, elapse = ocr(p)
        if result is None:
            out.write("(no text)\n")
            continue
        for item in result:
            # item: [box, text, score]
            text = item[1]
            score = item[2]
            out.write(f"{score:.3f}\t{text}\n")
        out.write(f"elapse={elapse}\n")
print("done ->", out_path)
