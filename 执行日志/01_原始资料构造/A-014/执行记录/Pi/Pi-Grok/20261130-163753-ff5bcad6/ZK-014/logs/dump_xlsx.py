import openpyxl
from pathlib import Path

base = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-014\input\materials\内审\lark-im-resources")
files = [
    "file_v3_0017n_0c0ec5fb-b230-4e8f-b570-881a776cffcg.xlsx",
    "file_v3_0017n_aa497ac8-3743-4f1d-ab91-55a325cb4f6g.xlsx",
    "file_v3_0017o_847126d2-4b18-4026-9f00-822c12835a9g.xlsx",
    "file_v3_0017o_842581cc-71fb-4309-9ecb-01d7a92b299g.xlsx",
]
for f in files:
    path = base / f
    wb = openpyxl.load_workbook(path, data_only=True)
    print("=" * 80)
    print("FILE:", f)
    print("SHEETS:", wb.sheetnames)
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"--- sheet: {sheet_name} dims={ws.dimensions} max_row={ws.max_row} max_col={ws.max_column}")
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=ws.max_column):
            vals = []
            for cell in row:
                v = cell.value
                if v is not None:
                    vals.append(f"{cell.coordinate}={v!r}")
            if vals:
                print(f"R{row[0].row}: " + " | ".join(vals))
    wb.close()
