from __future__ import annotations

import json
import sys
from pathlib import Path

from openpyxl import load_workbook


def main() -> None:
    path = Path(sys.argv[1])
    workbook = load_workbook(path, data_only=False, read_only=False)
    cached = load_workbook(path, data_only=True, read_only=False)
    print(json.dumps({
        "file": path.name,
        "sheet_names": workbook.sheetnames,
        "defined_names": list(workbook.defined_names),
        "calculation": str(workbook.calculation),
    }, ensure_ascii=False))
    for sheet in workbook.worksheets:
        cached_sheet = cached[sheet.title]
        print(json.dumps({
            "sheet": sheet.title,
            "state": sheet.sheet_state,
            "dimension": sheet.calculate_dimension(),
            "merged_ranges": [str(item) for item in sheet.merged_cells.ranges],
            "freeze_panes": str(sheet.freeze_panes) if sheet.freeze_panes else None,
        }, ensure_ascii=False))
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value is None:
                    continue
                cached_value = cached_sheet[cell.coordinate].value
                print(json.dumps({
                    "sheet": sheet.title,
                    "cell": cell.coordinate,
                    "value": cell.value,
                    "cached_value": cached_value,
                    "data_type": cell.data_type,
                    "number_format": cell.number_format,
                }, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
