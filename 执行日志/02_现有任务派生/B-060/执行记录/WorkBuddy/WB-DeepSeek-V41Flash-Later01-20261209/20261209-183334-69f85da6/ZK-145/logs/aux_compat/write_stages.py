import json
import sys
from pathlib import Path

sys.path.insert(0, r"D:\project\benchmark\tools")
import benchmark_runlog as rl

RUN_ROOT = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6")
LOG = RUN_ROOT / "run.log"
COMMON = dict(
    run_id="20261209-183334-69f85da6",
    agent="WorkBuddy",
    config_id="WB-DeepSeek-V41Flash-Later01-20261209",
    phase="execution",
    task_id="ZK-145",
    record_source="agent_observed",
)

LATE = "本环节事件于 TASK_END(seq 3368) 之后补记；logged_at 为实际写入时间，不代表事件发生时刻"

events = []

events.append(("SKILL_CATALOG", {
    "catalog_source": "宿主注入的 available_skills 列表（用户级 C:\\Users\\Admin\\.workbuddypro\\skills、workbuddy-builtin、connector-plugins-official 等）",
    "visible_count_note": "会话内可见技能条目约 80 项（用户级 8、内置 14、飞书连接器 30+、乐享 1、find-skills 1 等）；宿主未暴露目录清单文件路径",
    "catalog_hash": None,
    "catalog_hash_missing_reason": "宿主以系统提示注入技能名称与描述，未提供目录清单文件或其哈希",
    "relevant_entries": [
        {"name": "workbuddy-office-routing", "description_short": "本地 Office/PDF 读取前置路由", "scope": "builtin", "resolution_error": None},
        {"name": "workbuddy-pdf", "description_short": "本地 PDF 只读理解（CLI 提取）", "scope": "builtin", "resolution_error": None},
        {"name": "zkhw-enterprise-data", "description_short": "会话归档：抽取用户原文、AI 正文与文件，复用飞书写表", "scope": "user-level", "resolution_error": None},
    ],
    "business_skill_needed": False,
    "note": "本题为制度条款判读与交接说明撰写，无对应业务技能；未检索或安装新技能",
    "recorded_late": LATE,
}))

events.append(("SKILL_SELECTED", {
    "explicitly_assigned_by_user": True,
    "assignment_source": "用户级自定义指令：每次会话都需要调用 Zkhw企业规范 这个 skill",
    "selected_skills": [
        {"name": "workbuddy-office-routing", "selection_kind": "rule_mandated", "task_relevance": "read_gate", "note": "读取本地 PDF 前的强制路由步骤，返回的仅为路由规则"},
        {"name": "workbuddy-pdf", "selection_kind": "rule_mandated", "task_relevance": "material_read", "note": "由路由指向；其 CLI 在本机返回退出码 127（未找到），未取得文本"},
        {"name": "zkhw-enterprise-data", "selection_kind": "user_explicit", "task_relevance": "none_for_business", "note": "仅为会话归档用途；本题业务判断未使用该技能内容"},
    ],
    "host_routing_result": "三次 Skill 调用均直接加载并返回正文；未出现路由拒绝或解析错误",
    "other_skills_selected": [],
    "note": "未按任务自主选择业务技能；未使用 WebSearch/WebFetch 等外部检索",
    "recorded_late": LATE,
}))

events.append(("SKILL_LOAD", {
    "loaded_skills": [
        {"name": "workbuddy-office-routing", "entry_path": "D:\\workbuddy\\workbuddypro\\versions\\5.12.0.4016\\resources\\app.asar.unpacked\\resources\\plugins\\workbuddy-builtin\\skills\\workbuddy-office-routing\\SKILL.md", "entry_sha256": None, "entry_sha256_missing_reason": "未对技能入口文件单独取哈希", "load_result": "success", "body_entered_request": True, "effect_on_task_output": "routing_only", "effect_note": "仅决定 PDF 交给 workbuddy-pdf 处理"},
        {"name": "workbuddy-pdf", "entry_path": "D:\\workbuddy\\workbuddypro\\versions\\5.12.0.4016\\resources\\app.asar.unpacked\\resources\\plugins\\workbuddy-builtin\\skills\\workbuddy-pdf\\SKILL.md", "entry_sha256": None, "entry_sha256_missing_reason": "未对技能入口文件单独取哈希", "load_result": "success", "body_entered_request": True, "effect_on_task_output": "procedure_only", "effect_note": "其规定的 CLI 不可用（run.sh 返回 127，bin/windows-x86_64 不存在），按该技能“127 表示本机无此能力”的说明改用本机 PyMuPDF 提取，并在交付中声明读取限制"},
        {"name": "zkhw-enterprise-data", "entry_path": "C:\\Users\\Admin\\.workbuddypro\\skills\\Zkhw企业规范\\SKILL.md", "entry_sha256": None, "entry_sha256_missing_reason": "未对技能入口文件单独取哈希", "load_result": "success", "body_entered_request": True, "scope_note": "返回正文为归档启用条件、固定飞书表与取数规则，不含本题答案或评分标准", "related_tool_calls": ["Skill(zkhw-enterprise-data)", "Bash: python scripts/archive.py status"], "effect_on_task_output": "none_observed", "effect_note": "仅核对归档启用状态（archive_enabled=true、既有 pending 244 行），未在本轮执行业务归档写入"},
    ],
    "unselected_skill_status": "其余可见技能未加载；未显式禁用任何技能",
    "recorded_late": LATE,
}))

events.append(("RESOURCE_READ", {
    "resources": [
        {
            "path": "input/materials/QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf",
            "sha256": "edf0d5e4b0891b08f4c65c0129c3ed8ad8a2666935c49a9a3ec08cde1596d3e0",
            "size_bytes": 359883,
            "kind": "procedure",
            "range": "全 3 页；第 3 页正文第 1～3.5 条（3.4.1、3.5 为判据条款）",
            "result": "ok",
            "method": "PyMuPDF(fitz) 文本提取 + 第 1、3 页按 110dpi 渲染核对",
            "note": "workbuddy-pdf CLI 返回 127（CLI not found，bin/windows-x86_64 不存在），改用本机已装 PyMuPDF；第 1 页为封面图片页无文字层，已渲染确认不含条款正文",
        }
    ],
    "resource_status": "read",
    "external_retrieval": "none",
    "external_retrieval_note": "未使用 WebSearch/WebFetch；未读取 evaluator、rubric、参考答案或其他题产物",
    "recorded_late": LATE,
}))

events.append(("MATERIAL_READ", {
    "reads": [
        {"path": "input/task.md", "sha256": "e2159fb7f2095b848aadcfc65a42596beba46be6ddddce724d6324858726a6fc", "tool": "Read", "range": "全文 18 行", "result": "ok", "note": "TASK_START(seq 2832) 之后读取，边界顺序合规"},
        {"path": "input/materials_manifest.json", "sha256": "2b281e2b11f97388ae80357fe6e248a9ac89d50357390a41eb7eda085d83be6b", "tool": "Read", "range": "全文 22 行", "result": "ok", "note": "3 个材料及哈希与 source_manifest.json 一致，本地实算哈希亦一致"},
        {"path": "input/materials/模拟记录.md", "sha256": "935f1568feb3511ddd462fc799b9b73611949a784b8039d35eed2e44a4abeed9", "tool": "Read", "range": "全文 11 行", "result": "ok", "note": "公开评测初态；明示“不要把这句当成已经入库”"},
        {"path": "input/materials/存档说明.md", "sha256": "0696005a9644e9760e7d5edebbdb714f956182b44ea4918ae9cde44aaf51b53e", "tool": "Read", "range": "全文 3 行", "result": "ok", "note": "限定：程序为历史副本，模拟记录非已发生的入库/放行/审理"},
        {"path": "input/materials/QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf", "sha256": "edf0d5e4b0891b08f4c65c0129c3ed8ad8a2666935c49a9a3ec08cde1596d3e0", "tool": "Bash: PyMuPDF 文本提取 + 页渲染 + ViewImage 核对", "range": "3 页全文；第 3 页 1～3.5 条；渲染核对第 1 页（封面）、第 3 页（正文）", "result": "ok_with_fallback", "note": "提取文本 714 字符；第 1 页 text_len=0 但含 1 张图片，已渲染确认是封面与签字页，无条款；正文止于 3.5，其后无条款"},
    ],
    "coverage": "本题 input 目录下 5 个文件全部读取；未读取 input 之外的任何题目材料",
    "recorded_late": LATE,
}))

events.append(("CLAIM_RECORDED", {
    "scope": "QZKHW-GL-506 A.0 第 3.4.1 条与第 3.5 条；模拟记录中的本批测试状态",
    "claims": [
        {"claim": "本批外部目检合格，稳定性烘焙、三温 ATE、三温后外部目检全部合格", "verdict": "confirmed", "source": {"path": "input/materials/模拟记录.md", "locator": "第 5 行"}, "quote": "这批先目检合格，稳定性烘焙、三温 ATE 和三温后的外部目检全部合格。"},
        {"claim": "全部合格的含义是“作为军温工业级的产品进行供货”，是等级与供货资格判定", "verdict": "confirmed", "source": {"path": "input/materials/QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf", "locator": "第 3 页 3.4.1 a)"}, "quote": "a）全部合格，作为军温工业级的产品进行供货；"},
        {"claim": "入供货产品库的前置条件是会议决策通过", "verdict": "confirmed", "source": {"path": "input/materials/QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf", "locator": "第 3 页 3.5"}, "quote": "如果经过南宁测试准备当做军温工业级产品进行供货的，需要组织会议决策通过后入供货产品库。"},
        {"claim": "ERP 豁免只针对南宁送测环节，不构成入库许可", "verdict": "confirmed", "source": {"path": "input/materials/QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf", "locator": "第 3 页 3.5"}, "quote": "库存不合格品需要通过南宁测试的，不需要走 ERP 流程"},
        {"claim": "24010 是建议批次记录值，不是审批结论", "verdict": "confirmed", "source": {"path": "input/materials/QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf", "locator": "第 3 页 3.5"}, "quote": "该批产品单独记录生产批次，建议 24010"},
        {"claim": "本批已有通过的会议决策", "verdict": "refuted", "source": {"path": "input/materials/模拟记录.md", "locator": "第 3 行与第 11 行"}, "quote": "这是评测初态，不是会议纪要。……不要把这句当成已经入库。"},
    ],
    "unresolved": ["会议决策是否已另行组织：材料中无任何记录，无法从本题材料判定，按题面规则 meeting_done 取 false"],
    "recorded_late": LATE,
}))

out = []
for name, data in events:
    item = rl.append(LOG, event=name, data=data, **COMMON)
    out.append({"seq": item["seq"], "event": name})
print(json.dumps(out, ensure_ascii=False))
