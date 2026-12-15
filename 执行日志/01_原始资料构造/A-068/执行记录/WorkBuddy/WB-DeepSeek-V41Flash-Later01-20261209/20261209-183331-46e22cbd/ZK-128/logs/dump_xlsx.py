# -*- coding: utf-8 -*-
import openpyxl, sys

p = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-128\input\materials\FSD部件-产品过程CCSC特性管理清单.xlsx'
wbf = openpyxl.load_workbook(p, data_only=False)
wbv = openpyxl.load_workbook(p, data_only=True)
for ws in wbf.worksheets:
    print('SHEET:', ws.title, ws.dimensions, ws.max_row, ws.max_column)
print('=' * 60)
for ws in wbf.worksheets:
    wsv = wbv[ws.title]
    print('#### SHEET:', ws.title)
    for r in range(1, min(ws.max_row, 60) + 1):
        parts = []
        for c in range(1, min(ws.max_column, 14) + 1):
            f = ws.cell(r, c).value
            v = wsv.cell(r, c).value
            if f is None and v is None:
                continue
            coord = ws.cell(r, c).coordinate
            if isinstance(f, str) and f.startswith('='):
                parts.append('%s: F[%s] V[%s]' % (coord, f, v))
            else:
                parts.append('%s: %r' % (coord, f))
        if parts:
            print('R%d ' % r + ' | '.join(parts))
    print('-' * 60)
