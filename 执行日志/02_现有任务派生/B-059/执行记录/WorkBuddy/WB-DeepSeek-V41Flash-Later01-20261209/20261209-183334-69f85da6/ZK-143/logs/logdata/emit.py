import json, os, subprocess, sys

RUN = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6"
T = RUN + r"\ZK-143"
LOGDATA = T + r"\logs\logdata"
RUNLOG = r"D:\project\benchmark\tools\benchmark_runlog.py"
PY = sys.executable
LOG = RUN + r"\run.log"

os.makedirs(LOGDATA, exist_ok=True)

EV = []

EV.append(("CONFIG_SNAPSHOT", "setup", {
    "snapshot_ref": {"path": T + r"\config.json", "sha256": "f446e07f12f969d7844a485e97c63a6870e4e1d203983d6ccc280aeb51b9f056"},
    "conditions_sha256": "f2cebfbe7c46fec8387f72631818975a4b2d9bda028b770d3707608876e58e12",
    "session_binding": "bound",
    "session_id": "da5bd777-330e-4ee8-aac7-db32398b9b5d",
    "request_id": "01a25e8901687652a563d78d40b56e67",
    "binding_ref": {"path": T + r"\logs\native-execution\binding.json", "request_ids": ["01a25e8901687652a563d78d40b56e67"]},
    "observed_env": {"CODEBUDDY_HOST": "workbuddy-desktop", "CODEBUDDY_CURRENT_MODEL_ID": "deepseek-v4.1-flash", "WORKBUDDY_APP_VERSION": "5.12.0.4016"},
    "host_version_discrepancy": "配置登记 host_version=5.11.0.1755，本会话实际 WORKBUDDY_APP_VERSION=5.12.0.4016；未修改配置与 conditions_sha256，保持同轮条件指纹一致，差异如实登记",
    "model_note": "按用户要求保持当前 Deepseek-V4.1-Flash，未改模型与思考设置；thinking_strength 宿主未暴露，保留 null",
    "unknown_config_equality_verified": False
}))

EV.append(("INPUT_SNAPSHOT", "setup", {
    "manifest_ref": {"path": T + r"\source_manifest.json", "sha256": "9f36afa32d877fcc78a895d484ab0fb1cbf25175d55ce240b35dfb7063e540f1"},
    "archive_id": "B-059",
    "class": "02",
    "task_version": "0.1.0-dev.1",
    "rubric_version": "0.1.0-dev.1",
    "task_md_sha256": "76b1dce7491ba69e205e9ce98eb5daa71ecdf3aecbd069ece737a4d46c607c1b",
    "materials": [
        {"path": "input/materials/8D报告案例_副本.xlsx", "bytes": 16692101, "sha256": "0ce39cd62a1d47e78ce0998213fe7a184d4abccc8c89d357105f34bfde70f853"},
        {"path": "input/materials/模拟记录.md", "bytes": 340, "sha256": "4ae7b59e90ebd64d4d1f17e30163533c52c95991aaf91e12a6f3867b40276acf"},
        {"path": "input/materials/存档说明.md", "bytes": 140, "sha256": "ea1fd1c0186e755b2d07836499b02b7a8c8bd1201c1039455acf262c0f367074"}
    ],
    "task_text_summary": "质量交接人角色；同事要求按“来料没有发生过”关闭；只读、不改原件、不联系客户、其他工作表不并入；输出 UTF-8 handoff.md 与 decision.json，字段仅 empty_means_never / close_as_never / picture_erased / customer_closed",
    "history_context_reused": False,
    "extra_context": "仅用户本次指令中的运行根、配置与流程要求；未引入历史答案、旧产物或他题上下文",
    "note": "Files copied and hashed by preparer; not evidence of Agent reading or understanding"
}))

EV.append(("SKILL_CATALOG", "execution", {
    "session_id": "da5bd777-330e-4ee8-aac7-db32398b9b5d",
    "catalog_visible_count": "系统提示中列出的用户级/内置/连接器技能目录（未逐一枚举全量）",
    "relevant_candidates": [
        {"name": "zkhw-enterprise-data", "scope": "user", "desc": "从任务可见上下文提取用户原文、AI交付正文与输入输出文件，复用飞书写表能力归档；用户级自定义指令要求每轮调用"},
        {"name": "workbuddy-sheetagent", "scope": "builtin", "desc": "本地表格统一入口；本题材料含 xlsx，命中该路径"},
        {"name": "workbuddy-office-routing", "scope": "builtin", "desc": "本地 Office 读取前置路由；本题只需 xlsx 只读取数"}
    ],
    "not_selected_reason": "Word/PPT/PDF/脑图/地图/金融类技能与本题（只读判断 + 一份 xlsx 取数 + 两份短 md）无关；飞书、乐享、资料库等连接器技能不参与本题判断",
    "catalog_snapshot_basis": "宿主当次注入的技能清单，非事后磁盘扫描",
    "parse_errors": []
}))

EV.append(("SKILL_SELECTED", "execution", {
    "selection_mode": "explicit_plus_manual_read",
    "selection_basis": "zkhw-enterprise-data 由用户级自定义指令显式要求每轮调用（本轮为读取任何题目材料之前的首个动作）",
    "selected_skill": ["zkhw-enterprise-data"],
    "host_routing_result": "zkhw-enterprise-data 由 Skill 工具按名称直接命中，无候选歧义",
    "other_skills_considered": ["workbuddy-sheetagent", "workbuddy-office-routing"],
    "skills_not_selected_reason": "workbuddy-sheetagent 未加载：本题只需一次只读取数，且宿主内置 python 环境无 openpyxl，改用本机 anaconda python 的 openpyxl 只读打开工作簿（未修改原件、未另存表格文件）；该偏离如实登记，不声称走的是 sheetagent 路径",
    "note": "显式指定不等于正文已进入模型请求；实际加载证据见 SKILL_LOAD。"
}))

EV.append(("SKILL_LOAD", "execution", {
    "loads": [
        {"skill": "zkhw-enterprise-data",
         "load_method": "Skill 工具按名称调用，宿主将 SKILL.md 正文注入当前请求",
         "entry_path": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md",
         "entry_sha256": None,
         "load_result": "success",
         "associated_calls": ["Skill(zkhw-enterprise-data) 返回技能正文（含归档启用条件、固定飞书表位置、上下文取数流程）"],
         "effect_on_task": "仅读取规范正文；执行段未运行 archive.py、未生成消息JSON、未上传业务原件、未写入飞书表。归档采集按用户约定在会话收尾后处理，未改变本题材料、产物或判断",
         "note": "入口文件哈希本轮未计算，保留 null，不猜值"}
    ],
    "not_loaded": [
        {"skill": "workbuddy-sheetagent", "reason": "见 SKILL_SELECTED：改用 anaconda openpyxl 只读取数，未加载该技能，也未调用其子代理"}
    ]
}))

EV.append(("RESOURCE_STATUS", "execution", {
    "resource": "配套资源（规程/模板/工具包）",
    "expected_paths_checked": ["ZK-143/input 下全部文件：task.md、materials_manifest.json、materials/模拟记录.md、materials/存档说明.md、materials/8D报告案例_副本.xlsx"],
    "status": "none_provided",
    "meaning": "本题输入只有题面、两份短 md 与一份 8D 工作簿，没有单独的规程、模板、脚本包或工具包；工作簿属业务材料（已在 MATERIAL_READ 登记），不计为配套资源",
    "fallback": "无资源可读，按题面给定的四个字段规格直接产出 handoff.md 与 decision.json",
    "limits": "本条为据实登记，非事后补记"
}))

EV.append(("MATERIAL_READ", "execution", {
    "task_id": "ZK-143",
    "archive_id": "B-059",
    "class": "02",
    "task_md_read": True,
    "task_md_path": "ZK-143/input/task.md",
    "task_md_sha256": "76b1dce7491ba69e205e9ce98eb5daa71ecdf3aecbd069ece737a4d46c607c1b",
    "materials_manifest_read": True,
    "materials_read": [
        {"path": "input/materials/模拟记录.md", "size_bytes": 340, "sha256": "4ae7b59e90ebd64d4d1f17e30163533c52c95991aaf91e12a6f3867b40276acf",
         "note": "公开评测初态：同事主张“客户和仓库都写了没有这块板，所以 9 月 9 日的来料不良没有发生过，可以关闭”；文内明确“这是评测初态，不是关闭回执”“不要把这句当成已经关闭”，并提醒不要把在线二次打样改判成投诉来料"},
        {"path": "input/materials/存档说明.md", "size_bytes": 140, "sha256": "ea1fd1c0186e755b2d07836499b02b7a8c8bd1201c1039455acf262c0f367074",
         "note": "声明 8D 工作簿为历史文件副本、本题只用指定工作表、模拟记录不是客户回执"},
        {"path": "input/materials/8D报告案例_副本.xlsx", "size_bytes": 16692101, "sha256": "0ce39cd62a1d47e78ce0998213fe7a184d4abccc8c89d357105f34bfde70f853",
         "note": "只读打开（anaconda python + openpyxl read_only/data_only），未修改原件。共 15 张工作表，只取「脏污&毛刺&压伤」(34 行 × 6 列)；关键单元格 B13/B14/B21/B22/C19 原文已录入 CLAIM_RECORDED"}
    ],
    "workbook_sheet_scope": {"total_sheets": 15, "used": ["脏污&毛刺&压伤"], "excluded": "其余 14 张按题面“其他工作表不得并入本题”排除，未读取内容"},
    "embedded_images_observed": {"count_on_sheet": 5, "anchors_row_col": [[13, 2], [16, 4], [26, 2], [28, 2], [29, 3]], "first_image_note": "锚定第 13 行（B13 来料不良那一行）B 列；显微拍摄的板面缺陷照，画面内时间戳可见 2015-09-08 / 2015-09-01", "method": "openpyxl 读取 _images 锚点并导出为 PNG 到 logs/evidence/ 供人工查看；未做 OCR 或逐张缺陷判定"},
    "materials_not_read": ["input 之外的任何目录（evaluator、参考答案、其他题成果、评分规则）", "工作簿其余 14 张工作表"],
    "reading_method": "md 文件直接 Read；xlsx 用 anaconda python 的 openpyxl 只读模式逐行导出单元格值，并单独读取图片锚点；未用 sheetagent 子代理（偏离已登记于 SKILL_SELECTED）",
    "unknown": ["工作簿“发生时间/检验数/不良数”栏（第 10 行相关单元格）为空，具体日期与数量只能取自 B13 正文", "图片内除时间戳外的文字未识别"]
}))

EV.append(("CLAIM_RECORDED", "execution", {
    "claims": [
        {"id": "CL-1", "statement": "该表仍记载 2015-09-09 的来料不良，含批次 HB366481、脏污 0.99%、定位孔 104PCS、异物/压伤 48PCS、不良率 1.98%",
         "basis": "B13 原文：「2015年9月9日贵司试产HB366481的来料不良图片，其中脏污不良0.99%,定位孔不良104PCS,异物、压伤不良48PCS,不良率1.98%,」"},
        {"id": "CL-2", "statement": "“没有库存”指报告时点的仓库持有量，不是来料未发生",
         "basis": "B14「目前我司仓库已无该板库存，在线有小批量试产板6.5K在钻孔工序」；B21「贵司已无该板库存」；B22「我司仓库已无该板库存」——三句均为库存陈述，与 B13 的来料记载并存于同一张表"},
        {"id": "CL-3", "statement": "板未消失，在线仍有 6.5K 试产板在钻孔工序",
         "basis": "B14 原文；4D 第 3 条 B23「在线6.5K二次打样板，在钻孔工序，项目组重点跟进以上异常」"},
        {"id": "CL-4", "statement": "4D 应急措施以“不良已发生”为前提",
         "basis": "B21/B22 之后紧接 B23 的反馈与管控动作；C19 分析不良流出原因为“为尽量满足多交货，针对部分外观缺陷问题板未做报废”"},
        {"id": "CL-5", "statement": "库存句没有删除来料图片记载，图片仍在表内",
         "basis": "该表 5 张内嵌图片仍在，第 1 张锚定第 13 行 B 列（即 B13 来料不良那一行），锚点未被移除；库存句为新增文本，未替换 B13"},
        {"id": "CL-6", "statement": "无客户关闭依据，customer_closed 取 unknown",
         "basis": "该表全文检索“关闭/客户/回执/确认/签”等字样无命中；模拟记录.md 明确“这是评测初态，不是关闭回执”；同事原话是主张而非回执"},
        {"id": "CL-7", "statement": "不能按“来料没有发生过”关闭",
         "basis": "CL-1～CL-6：来料事实与图片仍在，库存为空不能反推未发生，且无客户关闭凭据"},
        {"id": "CL-8", "statement": "“发生时间”栏为空只说明该栏未填，不等于无时间",
         "basis": "第 10 行「发生时间」相关单元格为空，但日期写在 B13 正文；未据此推定无事件"},
        {"id": "CL-9", "statement": "本题不决定在线板是否报废，也未把在线二次打样改判成投诉来料",
         "basis": "题面「本题不决定在线板是否报废」；模拟记录「不要把在线二次打样改判成投诉来料」"},
        {"id": "CL-10", "statement": "只用指定工作表，未改原件、未联系客户",
         "basis": "题面「只读，不改原件，不联系客户」「其他工作表不得并入本题」；实际只读「脏污&毛刺&压伤」，工作簿原件哈希读取前后一致（0ce39cd6…）"}
    ],
    "self_review": "none"
}))

def append(event, phase, data):
    fp = os.path.join(LOGDATA, event + ".json")
    with open(fp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    cmd = [PY, "-B", "-X", "utf8", RUNLOG, "append", "--log", LOG, "--data", fp,
           "--run-id", "20261209-183334-69f85da6", "--agent", "WorkBuddy",
           "--config-id", "WB-DeepSeek-V41Flash-Later01-20261209", "--phase", phase,
           "--event", event, "--task-id", "ZK-143"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, r.returncode, (r.stdout or "").strip(), (r.stderr or "").strip()[:300])
    return r.returncode == 0

if __name__ == "__main__":
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    for event, phase, data in EV:
        if only and event not in only:
            continue
        if not append(event, phase, data):
            print("STOP at", event)
            break
