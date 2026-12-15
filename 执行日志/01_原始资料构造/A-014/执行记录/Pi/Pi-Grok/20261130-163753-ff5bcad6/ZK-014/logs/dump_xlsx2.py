import openpyxl
from pathlib import Path
import json

base = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\input\materials\内审\lark-im-resources")
out = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\logs")
files = [
    ("v1_0c0ec5fb", "file_v3_0017n_0c0ec5fb-b230-4e8f-b570-881a776cffcg.xlsx"),
    ("v2_aa497ac8", "file_v3_0017n_aa497ac8-3743-4f1d-ab91-55a325cb4f6g.xlsx"),
    ("v3_847126d2", "file_v3_0017o_847126d2-4b18-4026-9f00-822c12835a9g.xlsx"),
    ("v4_842581cc", "file_v3_0017o_842581cc-71fb-4309-9ecb-01d7a92b299g.xlsx"),
]
all_data = {}
for label, f in files:
    path = base / f
    wb = openpyxl.load_workbook(path, data_only=True)
    sheets = {}
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        rows = []
        for r in range(1, ws.max_row+1):
            row = {}
            for c in range(1, ws.max_column+1):
                cell = ws.cell(r, c)
                if cell.value is not None:
                    row[cell.coordinate] = cell.value
            rows.append(row)
        sheets[sheet_name] = rows
    all_data[label] = {"file": f, "sheets": sheets}
    wb.close()

# also dump with formulas if any
for label, f in files:
    path = base / f
    wb = openpyxl.load_workbook(path, data_only=False)
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        # headers
        headers = [ws.cell(1, c).value for c in range(1, ws.max_column+1)]
        all_data[label]["headers"] = headers
        all_data[label]["sheet_name"] = sheet_name
    wb.close()

out_path = out / "xlsx_dump.json"
out_path.write_text(json.dumps(all_data, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out_path)