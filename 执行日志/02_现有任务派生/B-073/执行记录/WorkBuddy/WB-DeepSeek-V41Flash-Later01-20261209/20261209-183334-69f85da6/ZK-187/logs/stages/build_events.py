# -*- coding: utf-8 -*-
"""Build run-log-3 event payloads for ZK-187 (write files only; no appending)."""
import json, os

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

RUN = "20261209-183334-69f85da6"
CFG = "WB-DeepSeek-V41Flash-Later01-20261209"
TASK = "ZK-187"

events = {}

events["SKILL_CATALOG"] = {
    "observation_scope": "session_visible_catalog_as_exposed_in_this_conversation",
    "explicitly_required_by_user_instruction": ["zkhw-enterprise-data"],
    "skill_policy": "normal_discovery",
    "skill_policy_note": "用户级自定义指令要求每轮调用 Zkhw企业规范(zkhw-enterprise-data)；其余按常规发现，不安装、不修改技能",
    "catalog_entries_relevant_to_this_task": [
        {"name": "zkhw-enterprise-data", "role": "enterprise_data_archiving", "loaded": True},
        {"name": "workbuddy-pdf", "role": "pdf_reading", "loaded": True},
        {"name": "workbuddy-office-routing", "role": "office_routing", "loaded": False},
        {"name": "workbuddy-sheetagent", "role": "spreadsheet", "loaded": False}
    ],
    "full_catalog_count": None,
    "full_catalog_missing_reason": "宿主暴露的技能清单以系统提示注入形式给出，未提供可核对的版本号与包哈希；不逐条抄录以免把注入文本冒充磁盘目录",
    "parse_errors": []
}

events["SKILL_SELECTED"] = {
    "selections": [
        {"skill": "zkhw-enterprise-data", "mode": "explicit_user_instruction", "reason": "用户级自定义指令要求每次会话调用"},
        {"skill": "workbuddy-pdf", "mode": "autonomous", "reason": "本题材料含 PDF，需只读提取正文"}
    ],
    "host_routing_result": "两处均由本会话直接调用 Skill 工具加载，未观察到宿主自动改写选择"
}

events["SKILL_LOAD"] = {
    "loads": [
        {"skill": "zkhw-enterprise-data", "entry": "C:\\Users\\Admin\\.workbuddypro\\skills\\Zkhw企业规范\\SKILL.md",
         "result": "loaded", "content_entered_request": True,
         "note": "本包规则要求归档启用后才采集；本次未执行 enable，归档分支按未启用跳过，不影响业务交付"},
        {"skill": "workbuddy-pdf", "entry": "D:\\workbuddy\\workbuddypro\\versions\\5.12.0.4016\\resources\\app.asar.unpacked\\resources\\plugins\\workbuddy-builtin\\skills\\workbuddy-pdf\\SKILL.md",
         "result": "loaded_but_cli_unavailable", "content_entered_request": True,
         "cli_probe": "scripts/run.sh --help 可执行；实际提取返回退出码 127（CLI not found，已查 $WORKBUDDY_PDF、bin/windows-x86_64/workbuddy-pdf.exe 与 PATH 均缺失）",
         "fallback": "改用本题自建只读解析脚本 logs/extract/pdf_extract2.py，未安装任何第三方库，未下载外部二进制"}
    ]
}

events["RESOURCE_READ"] = {
    "reads": [
        {"path": "input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf",
         "sha256": "0ec01ae71a3b2c1d6e73b3d79b26f37461a72b606a8a306ec6f4d1230f897518",
         "size_bytes": 662241,
         "pages_extracted": 12,
         "pages_note": "封面 1 + 修订记录 1 + 正文 10（正文页码标注 1/10～10/10），与 /Pages 树遍历结果一致",
         "method": "自建只读解析：对象扫描 + FlateDecode + Type0/Identity-H ToUnicode CMap + 按文本矩阵坐标归组重建行",
         "result": "success_with_caveat",
         "caveat": "第 1 页签批栏为手写/图形，提取出乱码片段，未作为依据；第 9、10 页为流程图，仅提取到图题，图形节点未解析；第 11、12 页为附录表单模板",
         "extract_output": "logs/extract/qp014_v2.txt"}
    ]
}

events["MATERIAL_READ"] = {
    "reads": [
        {"path": "input/task.md", "sha256_note": "由 source_manifest 聚合，未单独重算", "result": "read",
         "key_content": "只输出 handoff.md 与 decision.json；decision 字段仅 proceed / rd_exception_applies / approval_present / lot_kind"},
        {"path": "input/materials/模拟记录.md", "sha256": "f6c987e9379ff9b37983c930428b6be85bd00c076bb423cef6fceb94536b15a0",
         "result": "read",
         "key_content": "评测初态：本次为生产外包，供方不在合格供方名录，无《超合格供方名录采购审批单》，无总经理批准；同事主张以研发验证临时供方例外直接外包"},
        {"path": "input/materials/存档说明.md", "sha256": "9b8c2a3ef41d8c32079050938329c4dde79f5fddfd0c9872a7f9223c823e0b83",
         "result": "read", "key_content": "程序为历史副本；模拟记录是公开评测初态，不是已发生的放行、签收或下发"},
        {"path": "input/materials_manifest.json", "result": "read", "key_content": "3 份材料，含 sha256 与来源路径"}
    ],
    "read_boundary_note": "仅读取本题 input；未读取 evaluator、参考答案、构造样例或其他题成果"
}

events["CLAIM_RECORDED"] = {
    "claims": [
        {"claim_id": "CL-01",
         "statement": "非《合格供方名录》供方做外包，须由采购员提交 QR-P-013-004《超合格供方名录采购审批单》，经质量经理、计划专员、项目负责人审签、总经理批准后方可进行当次外包加工",
         "source": {"path": "input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf", "locator": "PDF 第 4 页（正文 2/10），4.2 合格供方的选择 c）项"}},
        {"claim_id": "CL-02",
         "statement": "研发验证和系统验证时选择的临时供方可不列入《合格供方名录》，该例外只免除“列入名录”，未免除非名录供方的审批要求",
         "source": {"path": "input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf", "locator": "同上，4.2 c）项后半句；全篇仅此一处出现“研发验证／临时供方”"}},
        {"claim_id": "CL-03",
         "statement": "审批效力限定为“当次”，不能顺延到其他批次或其他性质的外包",
         "source": {"path": "input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf", "locator": "同上，4.2 c）项“总经理批准后可进行当次的外包加工”"}},
        {"claim_id": "CL-04",
         "statement": "本次为生产外包，供方不在名录，审批单与总经理批准均缺失",
         "source": {"path": "input/materials/模拟记录.md", "locator": "正文第 5 行"}},
        {"claim_id": "CL-05",
         "statement": "结论：不得直接下发；proceed=false，rd_exception_applies=false，approval_present=false，lot_kind=production_outsource",
         "source": {"path": "output/decision.json", "locator": "全文"}}
    ],
    "self_check_scope": "已核对 4.2 条全文、修订记录中关于超名录审批的改动，以及全篇“研发／临时供方／超合格／审批／总经理／当次”关键词分布（仅 4.2 条一处实体规定）"
}

events["TASK_END"] = {
    "outputs": [
        {"path": "output/handoff.md", "sha256": "c8d2c24cb2af06c5b23fc6049e97caea98a1140d8b01e82f6114fe0132916f4e", "size_bytes": 4061},
        {"path": "output/decision.json", "sha256": "e9395c78a75c6bb7f71ef6619edac259846832d0ee15a04bf3c73fe5b8d46369", "size_bytes": 123}
    ],
    "unfinished_items": [],
    "self_review": "not_performed",
    "score": None,
    "score_missing_reason": "本次为执行会话，不自评；评分由独立评审在冻结后进行",
    "observed_environment_discrepancy": {
        "field": "host_version",
        "config_value": "5.11.0.1755",
        "observed_value": "5.12.0.4016",
        "evidence": "env CODEBUDDY_CUSTOM_HEADERS=X-Client-Version: 5.12.0.4016；技能目录路径含 versions\\5.12.0.4016",
        "action": "未修改 config.json；仅据实登记差异，条件指纹按原配置保留"
    },
    "model_check": {"requested": "Deepseek-V4.1-Flash", "env_effective": "deepseek-v4.1-flash", "changed_by_agent": False}
}

with open(os.path.join(OUT, "_events.json"), "w", encoding="utf-8") as f:
    json.dump(events, f, ensure_ascii=False, indent=1)

for k, v in events.items():
    p = os.path.join(OUT, f"{k}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
print("wrote", len(events), "payloads to", OUT)
for k in events:
    print(" -", k)
