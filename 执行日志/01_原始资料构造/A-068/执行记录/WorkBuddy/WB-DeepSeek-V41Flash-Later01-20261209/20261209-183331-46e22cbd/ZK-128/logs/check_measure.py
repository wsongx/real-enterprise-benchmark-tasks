# -*- coding: utf-8 -*-
import openpyxl
from openpyxl.utils import column_index_from_string

p = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-128\input\materials\FSD部件-产品过程CCSC特性管理清单.xlsx'
wb = openpyxl.load_workbook(p, data_only=False)
ws = wb.worksheets[0]
c0 = column_index_from_string('AE')
c1 = column_index_from_string('AX')
hits = 0
for r in range(3, ws.max_row + 1):
    for c in range(c0, c1 + 1):
        v = ws.cell(r, c).value
        if v is not None and str(v).strip() != '':
            print('命中 R%d %s=%r' % (r, ws.cell(r, c).coordinate, v))
            hits += 1
print('AE..AX 非空单元格数 =', hits)
print('第8行 AE..AX:', [ws.cell(8, c).value for c in range(c0, c1 + 1)])
