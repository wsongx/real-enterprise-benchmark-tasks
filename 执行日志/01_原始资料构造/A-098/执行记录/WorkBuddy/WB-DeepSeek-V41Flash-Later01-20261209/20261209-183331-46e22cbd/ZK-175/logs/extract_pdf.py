# -*- coding: utf-8 -*-
"""只读提取本题 PDF 文本，输出到本题 logs 目录，不改动原件。"""
import sys, os, json
import fitz

src = sys.argv[1]
outdir = sys.argv[2]
os.makedirs(outdir, exist_ok=True)

doc = fitz.open(src)
parts = []
meta = {"page_count": doc.page_count, "pages": []}
for i, page in enumerate(doc):
    txt = page.get_text("text")
    parts.append("===== PAGE %d =====\n%s" % (i + 1, txt))
    meta["pages"].append({"page": i + 1, "chars": len(txt.strip())})

with open(os.path.join(outdir, "content.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
with open(os.path.join(outdir, "meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)
print(json.dumps(meta, ensure_ascii=False))
