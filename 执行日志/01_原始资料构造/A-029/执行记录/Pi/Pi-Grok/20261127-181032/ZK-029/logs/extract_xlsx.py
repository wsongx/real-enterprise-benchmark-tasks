from openpyxl import load_workbook
path = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261127-181032\ZK-029\input\materials\ZKHW-AI应用-管理运营\files\28e6053666_合作平台半成品采购（适用时）\通知办理入库\生产完工入库通知单\2026.07.28-ZKC1075S生产完工入库通知单.xlsx"
wb = load_workbook(path, data_only=True)
for sheet in wb.sheetnames:
    ws = wb[sheet]
    print("===SHEET:", sheet, "dims:", ws.dimensions)
    for row in ws.iter_rows(values_only=False):
        vals = []
        for cell in row:
            if cell.value is not None:
                vals.append(f"{cell.coordinate}={cell.value!r}")
        if vals:
            print(" | ".join(vals))
