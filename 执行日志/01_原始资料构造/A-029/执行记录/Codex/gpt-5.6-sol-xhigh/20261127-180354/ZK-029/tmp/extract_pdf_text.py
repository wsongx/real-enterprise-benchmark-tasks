from __future__ import annotations

import json
import sys
from pathlib import Path

import pdfplumber


def main() -> None:
    for raw_path in sys.argv[1:]:
        path = Path(raw_path)
        with pdfplumber.open(path) as pdf:
            print(json.dumps({"file": path.name, "pages": len(pdf.pages)}, ensure_ascii=False))
            for page_number, page in enumerate(pdf.pages, 1):
                print(json.dumps({
                    "file": path.name,
                    "page": page_number,
                    "text": page.extract_text(layout=True) or "",
                }, ensure_ascii=False))


if __name__ == "__main__":
    main()
