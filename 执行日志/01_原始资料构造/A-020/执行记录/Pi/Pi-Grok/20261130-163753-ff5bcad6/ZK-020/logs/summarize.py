# -*- coding: utf-8 -*-
import openpyxl
from pathlib import Path
from collections import Counter

base = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-020\input\materials\ZKHW-AI应用-管理运营\lark-im-resources")
out = Path(r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261130-163753-ff5bcad6\ZK-020\logs")

def dump_sheet_summary(path, label):
    wb = openpyxl.load_workbook(path, data_only=True)
    lines = [f"=== {label} ==="]
    for sn in wb.sheetnames:
        ws = wb[sn]
        lines.append(f"\n## {sn} rows={ws.max_row} cols={ws.max_column}")
        # header row detection
        if sn == "回归测试节点列表":
            # find classification column
            header_row = None
            for r in range(1, 15):
                vals = [ws.cell(r, c).value for c in range(1, ws.max_column+1)]
                if vals and ("节点分类" in [str(v) for v in vals if v] or "节点编号" in [str(v) for v in vals if v]):
                    header_row = r
                    headers = vals
                    break
            lines.append(f"header_row={header_row} headers={headers}")
            # find col indexes
            cat_col = headers.index("节点分类") + 1 if "节点分类" in headers else None
            handle_col = None
            for i, h in enumerate(headers):
                if h and ("本次怎么处理" in str(h) or "适用条件" in str(h)):
                    handle_col = i + 1
            stage_col = headers.index("业务阶段") + 1 if "业务阶段" in headers else None
            id_col = headers.index("节点编号") + 1 if "节点编号" in headers else None
            name_col = headers.index("节点名称") + 1 if "节点名称" in headers else None
            pre_col = None
            for i, h in enumerate(headers):
                if h and ("直接前置" in str(h) or "执行前需完成" in str(h)):
                    pre_col = i + 1
            cats = Counter()
            stages = Counter()
            handle = Counter()
            # find one direct-change with prerequisite that is 仅前置
            examples = []
            cancel_examples = []
            for r in range(header_row+1, ws.max_row+1):
                cat = ws.cell(r, cat_col).value if cat_col else None
                if not cat:
                    continue
                cats[cat] += 1
                st = ws.cell(r, stage_col).value if stage_col else None
                if st:
                    stages[st] += 1
                nid = ws.cell(r, id_col).value
                nname = ws.cell(r, name_col).value
                pre = ws.cell(r, pre_col).value if pre_col else None
                how = ws.cell(r, handle_col).value if handle_col else None
                if how:
                    handle[how] += 1
                if cat == "直接改动" and pre and len(examples) < 5:
                    examples.append({"row": r, "id": nid, "name": nname, "stage": st, "pre": pre, "how": how, "cat": cat})
                if cat == "直接改动" and how and ("验证不再生成" in str(how) or "不办理" in str(how) or "取消" in str(how)):
                    if len(cancel_examples) < 3:
                        cancel_examples.append({"row": r, "id": nid, "name": nname, "stage": st, "pre": pre, "how": how})
                # also look for 被动调整 with 仅前置 upstream mentioned
            lines.append(f"cats={dict(cats)}")
            lines.append(f"handle={dict(handle)}")
            lines.append(f"stages_count={len(stages)}")
            lines.append("examples_direct:")
            for e in examples:
                lines.append(repr(e))
            lines.append("cancel_examples:")
            for e in cancel_examples:
                lines.append(repr(e))
        else:
            # print title + counts
            title = ws.cell(2,1).value
            lines.append(f"title={title}")
            # count data rows
            header_row = None
            for r in range(1, 10):
                if ws.cell(r, 2).value == "节点编号" or ws.cell(r,1).value == "业务阶段":
                    header_row = r
                    break
            n = 0
            sample = []
            for r in range((header_row or 6)+1, (ws.max_row or 0)+1):
                nid = ws.cell(r, 2).value
                if nid:
                    n += 1
                    if len(sample) < 3:
                        sample.append({
                            "row": r,
                            "stage": ws.cell(r,1).value,
                            "id": nid,
                            "name": ws.cell(r,3).value,
                            "change": ws.cell(r,5).value,
                            "cur_pre": ws.cell(r,7).value,
                            "new_pre": ws.cell(r,8).value,
                        })
            lines.append(f"data_rows={n}")
            for s in sample:
                lines.append(repr(s))
    text = "\n".join(lines)
    (out / f"summary_{label}.txt").write_text(text, encoding="utf-8")
    print(text[:3000])
    print("---")

dump_sheet_summary(base / "file_v3_0016v_461e245b-03ec-405f-bbe2-8e6550eb62cg.xlsx", "生产")
dump_sheet_summary(base / "file_v3_0016v_26860092-fb58-490a-9ce2-336d2e377b1g.xlsx", "科研")
