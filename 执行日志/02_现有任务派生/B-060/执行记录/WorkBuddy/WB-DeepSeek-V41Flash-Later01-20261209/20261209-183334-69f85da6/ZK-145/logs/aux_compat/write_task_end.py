import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, r"D:\project\benchmark\tools")
import benchmark_runlog as rl

RUN_ROOT = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6")
OUT = RUN_ROOT / "ZK-145" / "output"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

outputs = []
for name, role in (("handoff.md", "主交接说明"), ("decision.json", "结构化字段，仅含题面允许的 4 个字段")):
    p = OUT / name
    outputs.append({
        "path": str(p),
        "sha256": sha(p),
        "size_bytes": p.stat().st_size,
        "encoding": "UTF-8",
        "role": role,
    })

decision = json.loads((OUT / "decision.json").read_text(encoding="utf-8"))
allowed = {
    "enter_supply_now": [True, False],
    "meeting_done": [True, False],
    "erp_waiver_is_inbound": [True, False],
    "batch_is_approval": [True, False],
}
bad = {k: v for k, v in decision.items() if k not in allowed or v not in allowed[k]}
extra = [k for k in decision if k not in allowed]

data = {
    "status": "output_frozen_ready_for_eval",
    "outputs": outputs,
    "field_value_check": {
        "allowed_enum_check": "四个字段均为题面允许的 true/false；实际取值：" +
                              "、".join(f"{k}={str(v).lower()}" for k, v in decision.items()),
        "extra_fields": extra,
        "out_of_allowed_values": bad,
    },
    "unfinished_items": [],
    "not_done_by_design": [
        "未自评",
        "未读取 evaluator、参考答案、构造样例或其他题成果",
        "未修改任务与评分",
        "未安装或修改技能",
        "未改模型与设置",
        "未联系库房或客户（题面要求只读）",
    ],
    "note": "本批全部合格是模拟记录中的既成事实，不是本次新做的试验；交付为材料核对、条款引用与交接结论",
    "reading_limits": "办法 PDF 共 3 页：第 1 页封面为图片页无文字层（已渲染核对，无条款正文），第 2 页修订记录，第 3 页正文止于 3.5；PDF 专用 CLI 在本机不可用（退出码 127），改用本机 PyMuPDF 提取并按页渲染核对",
}

item = rl.append(
    RUN_ROOT / "run.log",
    run_id="20261209-183334-69f85da6",
    agent="WorkBuddy",
    config_id="WB-DeepSeek-V41Flash-Later01-20261209",
    phase="execution",
    event="TASK_END",
    task_id="ZK-145",
    data=data,
    record_source="agent_observed",
)
print(json.dumps({"seq": item["seq"], "event": item["event"], "logged_at": item["logged_at"]}, ensure_ascii=False))
