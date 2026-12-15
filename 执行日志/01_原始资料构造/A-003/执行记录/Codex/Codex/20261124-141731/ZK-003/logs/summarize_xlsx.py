import json
import sys
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook


FILES = [
    ("file_v3_0017a_95823ba1-f835-43ef-a863-8d29d247135g.xlsx", "集成电路-科研"),
    ("file_v3_0017a_fb0fff91-863e-42f7-ba0a-60349355cdbg.xlsx", "电源模块-生产"),
    ("file_v3_0017a_64f37d5d-94ed-46e1-a5f7-010bce1c946g.xlsx", "电源模块-科研"),
    ("file_v3_0017a_ca39bae5-7fcf-4cf5-bb32-a28e3bccb56g.xlsx", "集成电路-生产"),
]

ACTUAL_COLUMNS = {"F": 5, "L": 11, "Q": 16, "V": 21, "AA": 26}
DIFF_COLUMNS = {"D": 3, "J": 9, "O": 14, "T": 19, "Y": 24}
CLASS_COLUMNS = {"E": 4, "K": 10, "P": 15, "U": 20, "Z": 25}


def present(value):
    return value is not None and str(value).strip() != ""


def summarize(path: Path, label: str) -> dict:
    workbook = load_workbook(path, read_only=True, data_only=False)
    sheet = workbook["对照清单"]
    rows = []
    process_values = Counter()
    for excel_row, values in enumerate(sheet.iter_rows(min_row=3, values_only=True), start=3):
        if not any(present(value) for value in values):
            continue
        rows.append((excel_row, values))
        if present(values[0]):
            process_values[str(values[0]).strip()] += 1
    result = {
        "label": label,
        "file": path.name,
        "sheet": sheet.title,
        "data_rows": len(rows),
        "excel_row_range": [rows[0][0], rows[-1][0]] if rows else None,
        "process_values": dict(process_values),
        "actual_nonblank": {
            col: sum(present(values[index]) for _, values in rows)
            for col, index in ACTUAL_COLUMNS.items()
        },
        "difference_nonblank": {
            col: sum(present(values[index]) for _, values in rows)
            for col, index in DIFF_COLUMNS.items()
        },
        "classification_nonblank": {
            col: sum(present(values[index]) for _, values in rows)
            for col, index in CLASS_COLUMNS.items()
        },
    }
    workbook.close()
    return result


if __name__ == "__main__":
    base = Path(sys.argv[1])
    print(
        json.dumps(
            [summarize(base / name, label) for name, label in FILES],
            ensure_ascii=False,
            indent=2,
        )
    )
