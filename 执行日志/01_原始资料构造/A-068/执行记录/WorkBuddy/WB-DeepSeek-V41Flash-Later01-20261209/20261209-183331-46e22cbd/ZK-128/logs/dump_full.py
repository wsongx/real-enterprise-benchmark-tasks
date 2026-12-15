# -*- coding: utf-8 -*-
import openpyxl

p = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-128\input\materials\FSD部件-产品过程CCSC特性管理清单.xlsx'
wb = openpyxl.load_workbook(p, data_only=False)
ws = wb.worksheets[0]
# 列出 O..AX 列（第15列以后）任何非空内容，判断是否存在实测记录列
found = False
for r in range(1, ws.max_row + 1):
    for c in range(15, ws.max_column + 1):
        v = ws.cell(r, c).value
        if v is not None and str(v).strip() != '':
            print('R%d %s = %r' % (r, ws.cell(r, c).coordinate, v))
            found = True
if not found:
    print('O..AX 列全部为空：工作簿无实测记录列')
print('---- 合并单元格 ----')
print([str(x) for x in ws.merged_cells.ranges])
print('---- 第8行完整 ----')
for c in range(1, ws.max_column + 1):
    v = ws.cell(8, c).value
    if v is not None:
        print(ws.cell(8, c).coordinate, repr(v))
print('---- 第13行完整 ----')
for c in range(1, ws.max_column + 1):
    v = ws.cell(13, c).value
    if v is not None:
        print(ws.cell(13, c).coordinate, repr(v))
