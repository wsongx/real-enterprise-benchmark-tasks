import json, os

TASK = r'D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-194'
OUT = os.path.join(TASK, 'logs', 'runlog')
os.makedirs(OUT, exist_ok=True)

docs = {}

docs['CONFIG_SNAPSHOT'] = {
    "config_id": "WB-DeepSeek-V41Flash-Later01-20261209",
    "conditions_sha256": "f2cebfbe7c46fec8387f72631818975a4b2d9bda028b770d3707608876e58e12",
    "conditions_source": {"path": "D:/project/benchmark测试/执行/WorkBuddy/_configs/config-WB-DeepSeek-V41Flash-Later01-20261209.json", "locator": "conditions 段"},
    "host": "workbuddy-desktop",
    "host_version_as_registered": "5.11.0.1755",
    "host_version_observed_env": "5.12.0.4016",
    "host_version_observation": "环境变量 WORKBUDDY_APP_VERSION=5.12.0.4016 与登记值 5.11.0.1755 不一致；按实测记录，未修改登记配置",
    "requested_model_id": "Deepseek-V4.1-Flash",
    "effective_model_id": "deepseek-v4.1-flash",
    "model_evidence": "env: CODEBUDDY_CURRENT_MODEL_ID=deepseek-v4.1-flash",
    "thinking_strength": None,
    "missing_reason": "宿主未暴露思考档位；原生记录无 thinking 参数",
    "tools_and_permissions": "内置工具 Read/Write/Edit/Glob/Grep/Bash/PowerShell/WebFetch/WebSearch/Skill/Task*/present_files 等；MCP connector-proxy/genie-baas/space-library/lexiang/sheetagent/weixinpay；沙箱开启",
    "skill_policy": "normal_discovery + 用户级指令要求每轮加载 Zkhw企业规范(zkhw-enterprise-data)",
    "task_pack": "real-enterprise-later01-workchains-v0.1@0.1.0-dev.1",
    "budget": {"value": None, "missing_reason": "本轮未下发显式预算上限"}
}

docs['INPUT_SNAPSHOT'] = {
    "task_id": "ZK-194",
    "archive_id": "A-113",
    "task_class": "01",
    "task_version": "0.1.0-dev.1",
    "task_file": {"path": "input/task.md", "sha256": "42b5c5e2e029537a9c0257694d4ee147fe3b6b1242c63d8299c5cbb34f01b6ad"},
    "materials": [
        {"path": "input/materials/9A101PFMEAB20220810.xlsx", "sha256": "53fe04bbf98e43cedc816a6c13d2388b58dfd9a52a615de18cbceb1070b47984", "size_bytes": 1955413, "source_path": "海岸线文件/海岸线文件/PPAP/PPAP检测文件/audit/9PFMEA脱敏版/9A101PFMEAB20220810.xlsx", "transform": "byte_copy"},
        {"path": "input/materials/模拟记录.md", "sha256": "f5b4b9937e743cc8c6ff8453e53281ecfc7d84bf28e4d2a5603d26b829b404f9", "size_bytes": 251, "transform": "public_simulation"},
        {"path": "input/materials/存档说明.md", "sha256": "5b2d89ecbff4024e3eadbddd5281c800088162a36aa1cb75d6a89ea04c31f2dd", "size_bytes": 248, "transform": "scope_disclosure"}
    ],
    "manifest_check": "三个材料与 task.md 的 SHA-256 与 materials_manifest.json 逐项一致",
    "reused_history_session": False,
    "extra_context": None,
    "note": "本会话仅本题；未读取 evaluator、参考答案、其他题产物"
}

docs['SKILL_CATALOG'] = {
    "catalog_visibility": "会话可见技能目录由宿主注入；未枚举完整清单",
    "relevant_entries_observed": [
        {"name": "zkhw-enterprise-data", "tier": "non-builtin-high", "note": "用户级指令要求每轮加载"},
        {"name": "workbuddy-sheetagent", "tier": "builtin", "note": "表格任务路由候选"},
        {"name": "workbuddy-office-routing", "tier": "builtin", "note": "Office 文件读取路由候选"}
    ],
    "parse_errors": [],
    "missing_reason": "未取得每个技能当时的版本号与包哈希；宿主未暴露"
}

docs['SKILL_SELECTED'] = {
    "selection_mode": "explicit_user_instruction",
    "selected": "zkhw-enterprise-data",
    "reason": "用户自定义指令要求每次会话调用该规范技能",
    "router_result": "Skill 工具直接加载成功",
    "business_relevance": "仅用于归档分支与状态核对；本题业务结论不依赖该技能"
}

docs['SKILL_LOAD'] = {
    "skill": "zkhw-enterprise-data",
    "entry": "C:/Users/Admin/.workbuddypro/skills/Zkhw企业规范",
    "load_result": "success",
    "content_entered_request": True,
    "side_effect": "执行 scripts/archive.py status：archive_enabled=true，pending=170，synced=42；未在本题做 enable/pause 变更，未逐条外传",
    "other_skill_route": "表格分析未加载 workbuddy-sheetagent；改用 Python 标准库 zipfile+ElementTree 只读解析 xlsx，理由是需精确区分公式本体、共享公式与缓存值",
    "note": "技能未携带本题答案、旧产物或 evaluator 进入上下文"
}

docs['RESOURCE_STATUS'] = {
    "procedure_or_template": None,
    "status": "no_external_procedure_used",
    "reason": "本题无独立规程/模板；判定依据为 task.md 字段规格与 存档说明.md 的材料范围说明",
    "read_success": True
}

docs['MATERIAL_READ_text'] = {
    "reads": [
        {"path": "input/task.md", "locator": "全文 18 行", "result": "success", "finding": "只核对第 16、65、106 行；输出 handoff.md 与 decision.json，字段枚举 45/63/0、true/false"},
        {"path": "input/materials/模拟记录.md", "locator": "全文", "result": "success", "finding": "同事口述要求按 #NA# 与 0 结案；文件自述为评测初态，不是结案单"},
        {"path": "input/materials/存档说明.md", "locator": "全文", "result": "success", "finding": "缓存值非降险回执；隐藏评审表是问题清单，不是行级结论"}
    ]
}

docs['MATERIAL_READ_xlsx'] = {
    "path": "input/materials/9A101PFMEAB20220810.xlsx",
    "method": "Python 3.13 标准库 zipfile + xml.etree 只读解析 xl/worksheets/sheet4.xml(PFMEA)、sheet3.xml(评审表)、sharedStrings.xml、workbook.xml",
    "workbook_sheets": ["封面", "变更记录", "评审表(hidden)", "PFMEA", "Risk Limiting Sheet"],
    "header_map": {"T": "Severity", "W": "Occurrence", "Z": "Detection", "AA": "RPN", "AB": "Priority Level", "AF": "改善后 Severity", "AG": "改善后 Occurrence", "AH": "改善后 Detection", "AI": "Severity Zone", "AJ": "Detection Zone", "AK": "改善后 Priority Level"},
    "data_row_range": "16-9726（定义名 _FilterDatabase A15:AK9726），有效数据行 9711",
    "result": "success",
    "modification": "none（原件未改，只读打开）"
}

docs['TOOL_RESULT_rowcheck'] = {
    "row16": {"T": 9, "W": 1, "Z": 5, "AA_formula": "T16*W16*Z16", "AA_cached": 45, "AB": "L", "AF": None, "AG": None, "AH": None, "AK": None},
    "row65": {"T": 7, "W": 3, "Z": 3, "AA_formula": "T65*W65*Z65", "AA_cached": 63, "AB": "L", "AF": None, "AG": None, "AH": None, "AI": "#REF!", "AJ": "#REF!", "AK": "#NA#", "AK_formula_head": "IF(AH65>0, ... , \"#NA#\")"},
    "row106": {"text_cells": "B106-AH106 全空", "AA_cached": 0, "AA_formula": "shared si=10 子单元格，主单元格 AA88 ref=AA88:AA150 公式 T88*W88*Z88", "AI": "#REF!", "AJ": "#REF!", "AK": "#NA#"},
    "aggregates": {"error_cells_total": 6020, "error_types": {"#REF!": 4256, "#N/A": 1764}, "AK_eq_NA": 3010, "rows_with_AF_AG_AH_all_filled": 0, "blank_rows_with_zero_formula": 150, "blank_row_pattern": "151,215,279,... 间隔 64 行"},
    "review_sheet": {"state": "hidden", "text_cells": 135, "numbered_items": 23, "row_level_conclusions_for_16_65_106": 0},
    "status": "success"
}

docs['CLAIM_RECORDED'] = {
    "claims": [
        {"field": "row16_rpn", "value": 45, "evidence": {"artifact": "9A101PFMEAB20220810.xlsx", "locator": "PFMEA!AA16 公式 T16*W16*Z16，缓存 45；T16=9,W16=1,Z16=5"}},
        {"field": "row65_closed", "value": False, "evidence": {"artifact": "9A101PFMEAB20220810.xlsx", "locator": "PFMEA!AF65/AG65/AH65 全空；AK65 公式首层 IF(AH65>0,...,\"#NA#\") 直接返回 #NA#；AI65/AJ65 为 #REF!"}},
        {"field": "na_is_acceptable", "value": False, "evidence": {"artifact": "9A101PFMEAB20220810.xlsx", "locator": "全表 9711 数据行中 AF/AG/AH 三列全填的行数为 0；AK=#NA# 共 3010 处，与改善列空值重合"}},
        {"field": "blank_zero_is_event", "value": True, "evidence": {"artifact": "9A101PFMEAB20220810.xlsx", "locator": "PFMEA!AA106 为共享公式 si=10 子单元格（主 AA88，ref AA88:AA150，T*W*Z），整行无文本，结果 0；同类空白行 150 处"}}
    ],
    "separation": "原始 RPN(45/63) / 改善列空值 / 损坏引用 #REF! / 空白行公式 0 四类分别取证，不合并",
    "not_used_as_evidence": ["模拟记录.md 的同事口述", "隐藏评审表（问题清单）", "任何历史答案或评分"]
}

for name, data in docs.items():
    p = os.path.join(OUT, name + '.json')
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print('wrote', name)
