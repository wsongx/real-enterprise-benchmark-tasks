import json
import sys
from pathlib import Path

from openpyxl import load_workbook


def inspect_row(path: Path, row_number: int) -> dict:
    workbook = load_workbook(path, read_only=True, data_only=False)
    result = {
        "path": str(path),
        "sheets": [],
        "target_row": row_number,
        "target_cells": [],
    }
    for sheet in workbook.worksheets:
        result["sheets"].append(
            {"name": sheet.title, "max_row": sheet.max_row, "max_column": sheet.max_column}
        )
    sheet = workbook["对照清单"]
    for cell in sheet[row_number]:
        if cell.value is not None:
            result["target_cells"].append(
                {"coordinate": cell.coordinate, "value": cell.value}
            )
    workbook.close()
    return result


if __name__ == "__main__":
    base = Path(sys.argv[1])
    requests = [
        ("file_v3_0017a_95823ba1-f835-43ef-a863-8d29d247135g.xlsx", 3),
        ("file_v3_0017a_ca39bae5-7fcf-4cf5-bb32-a28e3bccb56g.xlsx", 37),
    ]
    print(
        json.dumps(
            [inspect_row(base / name, row) for name, row in requests],
            ensure_ascii=False,
            indent=2,
        )
    )
