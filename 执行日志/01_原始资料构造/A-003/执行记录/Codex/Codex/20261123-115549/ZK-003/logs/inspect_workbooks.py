import json
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(r"D:\project\benchmark测试\执行\Codex\Codex\20261123-115549\ZK-003\input\materials\内审\lark-im-resources")
OUT = Path(r"D:\project\benchmark测试\执行\Codex\Codex\20261123-115549\ZK-003\logs\workbook_inspection.json")

FILES = {
    "集成电路-科研": "file_v3_0017a_95823ba1-f835-43ef-a863-8d29d247135g.xlsx",
    "电源模块-生产": "file_v3_0017a_fb0fff91-863e-42f7-ba0a-60349355cdbg.xlsx",
    "电源模块-科研": "file_v3_0017a_64f37d5d-94ed-46e1-a5f7-010bce1c946g.xlsx",
    "集成电路-生产": "file_v3_0017a_ca39bae5-7fcf-4cf5-bb32-a28e3bccb56g.xlsx",
}


def text(value):
    if value is None:
        return None
    return str(value)


result = {"reader": "openpyxl read_only=True, data_only=False", "workbooks": []}
for label, filename in FILES.items():
    path = ROOT / filename
    wb = load_workbook(path, read_only=True, data_only=False)
    wb_record = {"label": label, "filename": filename, "sheets": []}
    for ws in wb.worksheets:
        dimension = ws.calculate_dimension(force=True)
        max_row = ws.max_row or 0
        max_column = ws.max_column or 0
        if max_row == 0 or max_column == 0:
            wb_record["sheets"].append(
                {"sheet": ws.title, "dimension": dimension, "empty": True}
            )
            continue
        headers = [text(ws.cell(2, c).value) for c in range(1, max_column + 1)]
        rows = []
        for r in range(3, max_row + 1):
            values = [text(ws.cell(r, c).value) for c in range(1, max_column + 1)]
            if any(v not in (None, "") for v in values):
                rows.append({"row": r, "values": values})
        blank_counts = {}
        for idx, header in enumerate(headers):
            key = header or f"column_{idx + 1}"
            blank_counts[key] = sum(1 for row in rows if row["values"][idx] in (None, ""))
        wb_record["sheets"].append(
            {
                "sheet": ws.title,
                "dimension": dimension,
                "max_row": max_row,
                "max_column": max_column,
                "headers": headers,
                "nonempty_data_rows": len(rows),
                "blank_counts": blank_counts,
                "first_two_rows": rows[:2],
                "all_rows": rows,
            }
        )
    result["workbooks"].append(wb_record)

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(
    json.dumps(
        {
            "output": str(OUT),
            "workbooks": [
                {
                    "label": wb["label"],
                    "sheets": [
                        {
                            "sheet": s["sheet"],
                            "rows": s.get("nonempty_data_rows", 0),
                            "columns": s.get("max_column", 0),
                            "empty": s.get("empty", False),
                            "blank_actual_action": s.get("blank_counts", {}).get("实际执行情况"),
                            "blank_action_diff": s.get("blank_counts", {}).get("流程与制度的差异分析"),
                        }
                        for s in wb["sheets"]
                    ],
                }
                for wb in result["workbooks"]
            ],
        },
        ensure_ascii=False,
        indent=2,
    )
)
