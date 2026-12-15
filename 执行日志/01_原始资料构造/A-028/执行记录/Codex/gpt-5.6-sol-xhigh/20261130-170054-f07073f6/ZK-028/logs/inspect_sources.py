from __future__ import annotations

import json
from pathlib import Path

from docx import Document
from pypdf import PdfReader


TASK_ROOT = Path(r"D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6\ZK-028")
INPUT = TASK_ROOT / "input" / "materials"
OUT = TASK_ROOT / "logs" / "source-extract.json"


def rel(path: Path) -> str:
    return path.relative_to(TASK_ROOT / "input").as_posix()


def extract_docx(path: Path) -> dict:
    document = Document(path)
    paragraphs = []
    for index, paragraph in enumerate(document.paragraphs, start=1):
        text = paragraph.text.strip()
        if text:
            paragraphs.append(
                {
                    "paragraph": index,
                    "style": paragraph.style.name if paragraph.style else None,
                    "text": text,
                }
            )
    tables = []
    for table_index, table in enumerate(document.tables, start=1):
        rows = []
        for row_index, row in enumerate(table.rows, start=1):
            rows.append(
                {
                    "row": row_index,
                    "cells": ["\n".join(p.text for p in cell.paragraphs).strip() for cell in row.cells],
                }
            )
        tables.append({"table": table_index, "rows": rows})
    return {"path": rel(path), "paragraphs": paragraphs, "tables": tables}


def extract_pdf(path: Path) -> dict:
    reader = PdfReader(path)
    pages = []
    for page_index, page in enumerate(reader.pages, start=1):
        pages.append({"page": page_index, "text": (page.extract_text() or "").strip()})
    return {"path": rel(path), "page_count": len(reader.pages), "pages": pages}


docx_files = sorted(INPUT.rglob("*.docx"))
pdf_by_hash = {}
for path in sorted(INPUT.rglob("*.pdf")):
    import hashlib

    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest not in pdf_by_hash:
        pdf_by_hash[digest] = {"canonical": path, "duplicates": []}
    else:
        pdf_by_hash[digest]["duplicates"].append(rel(path))

result = {
    "docx": [extract_docx(path) for path in docx_files],
    "pdf": [],
}
for digest, item in pdf_by_hash.items():
    extracted = extract_pdf(item["canonical"])
    extracted["sha256"] = digest
    extracted["duplicate_paths"] = item["duplicates"]
    result["pdf"].append(extracted)

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"output": str(OUT), "docx": len(result["docx"]), "unique_pdf": len(result["pdf"])}, ensure_ascii=False))
