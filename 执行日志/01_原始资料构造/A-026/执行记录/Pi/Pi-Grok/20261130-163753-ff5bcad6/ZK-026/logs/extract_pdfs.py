# -*- coding: utf-8 -*-
import fitz
import json
import os

out_dir = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-026\logs"
paths = [
    r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-026\input\materials\内审\lark-im-resources\file_v3_0017d_b0d82751-6fd2-4a16-a114-504437d46bag.pdf",
    r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-026\input\materials\内审\lark-im-resources\file_v3_0017d_606db807-0e24-4957-94f3-ec41102e0d4g.pdf",
]

for path in paths:
    name = os.path.basename(path)
    print("====", name, "====")
    doc = fitz.open(path)
    print("pages", doc.page_count)
    report = {"file": name, "pages": []}
    for i, page in enumerate(doc):
        text = page.get_text()
        print("--- page", i + 1, "---")
        print(text)
        page_info = {"page": i + 1, "text": text, "spans": []}
        blocks = page.get_text("dict")["blocks"]
        for b in blocks:
            if b.get("type") != 0:
                continue
            for line in b.get("lines", []):
                for s in line.get("spans", []):
                    span = {
                        "color": s.get("color"),
                        "size": s.get("size"),
                        "flags": s.get("flags"),
                        "text": s.get("text", ""),
                    }
                    page_info["spans"].append(span)
                    print(
                        "  SPAN color=%s size=%s flags=%s text=%r"
                        % (span["color"], span["size"], span["flags"], span["text"])
                    )
        report["pages"].append(page_info)
    out_path = os.path.join(out_dir, name + ".extract.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("wrote", out_path)
