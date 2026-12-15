# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path

base = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-020\input\materials\ZKHW-AI应用-管理运营\lark-im-resources")
files = [
    "file_v3_0016v_461e245b-03ec-405f-bbe2-8e6550eb62cg.xlsx",  # 生产
    "file_v3_0016v_26860092-fb58-490a-9ce2-336d2e377b1g.xlsx",  # 科研
]
out_dir = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-020\logs")

for fname in files:
    path = base / fname
    wb = openpyxl.load_workbook(path, data_only=True)
    label = "生产" if "461e" in fname else "科研"
    report = []
    report.append(f"=== {label}: {fname} ===")
    report.append(f"sheets: {wb.sheetnames}")
    for sn in wb.sheetnames:
        ws = wb[sn]
        report.append(f"\n--- sheet: {sn} dims={ws.dimensions} max_row={ws.max_row} max_col={ws.max_column} ---")
        # print first 5 rows fully, then sample
        for r in range(1, min(ws.max_row or 0, 80) + 1):
            vals = []
            for c in range(1, (ws.max_column or 0) + 1):
                v = ws.cell(r, c).value
                if v is not None:
                    vals.append(f"C{c}={v!r}")
            if vals:
                report.append(f"R{r}: " + " | ".join(vals))
        if (ws.max_row or 0) > 80:
            report.append(f"... truncated, total rows {ws.max_row}")
    text = "\n".join(report)
    outp = out_dir / f"xlsx_{label}.txt"
    outp.write_text(text, encoding="utf-8")
    print(f"wrote {outp} chars={len(text)}")
