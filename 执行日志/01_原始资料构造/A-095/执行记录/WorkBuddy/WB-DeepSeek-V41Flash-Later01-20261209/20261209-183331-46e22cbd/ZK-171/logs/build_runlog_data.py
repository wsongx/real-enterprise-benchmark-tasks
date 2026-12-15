import json, os

LOG = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\run.log'
ROOT = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd'
T = ROOT + r'\ZK-171'
RUN = '20261209-183331-46e22cbd'
CFG = 'WB-DeepSeek-V41Flash-Later01-20261209'

events = []

# 1. SKILL_CATALOG
events.append(('setup', 'SKILL_CATALOG', {
    "visible_catalog_scope": "宿主本次会话注入的可用技能清单（用户级 skills 目录 + workbuddy-builtin + 连接器插件 skills），本次注入约 60 项；此处只登记与本题实际相关的条目及路由事实，不复制全量清单正文。",
    "relevant_entries": [
        {"name": "zkhw-enterprise-data（ZKHW企业规范）", "scope": "user", "enabled": True,
         "note": "用户级自定义指令要求每轮加载；本题已加载，见 SKILL_LOAD"},
        {"name": "workbuddy-pdf", "scope": "builtin", "enabled": True,
         "note": "PDF 只读解析技能；本题用于读取 Q/ZKHW-QP-025 程序 PDF，其 CLI 在本机不可用（见 TOOL_ERROR）"},
        {"name": "workbuddy-office-routing", "scope": "builtin", "enabled": True,
         "note": "未选择：交付物为 md+json，无 Office 文档读写需求"},
        {"name": "workbuddy-sheetagent", "scope": "builtin", "enabled": True,
         "note": "未选择：本题无表格文件"},
        {"name": "workbuddy-docx", "scope": "builtin", "enabled": True,
         "note": "未选择：题面要求 UTF-8 markdown 与 JSON，未要求 docx"}
    ],
    "parse_errors": [],
    "catalog_observed_at": "2026-12-10T10:31:57+08:00",
    "observation_limit": "宿主未暴露技能目录的完整快照接口；本条为会话内实际可见清单的登记，不是磁盘目录清单，也不能证明各技能正文已进入请求。"
}))

# 2. SKILL_SELECTED
events.append(('execution', 'SKILL_SELECTED', {
    "selections": [
        {"skill": "zkhw-enterprise-data", "trigger": "explicit",
         "trigger_source": "用户级自定义指令（每次会话调用 Zkhw 企业规范），并已写入本轮 config 的 skill_policy_note",
         "host_routing_result": "Skill 工具加载成功，正文注入本次请求",
         "purpose_in_task": "会话归档口径；不参与本题业务判断",
         "observed_side_effect": "加载后执行只读 status 查询，返回 archive_enabled=true（transport=native，绑定固定多维表格）；本题未执行 capture/sync 外传分支，原因见 SKILL_LOAD"},
        {"skill": "workbuddy-pdf", "trigger": "autonomous",
         "trigger_source": "任务需读取 input/materials 下的程序文件 PDF",
         "host_routing_result": "Skill 工具加载成功；其 CLI 在本机不可用（退出码 127），改用本题自写纯标准库解析器",
         "purpose_in_task": "PDF 只读解析"}
    ],
    "not_selected": [
        {"skill": "workbuddy-office-routing", "reason": "交付物为 handoff.md 与 decision.json，无 Office 文件生成或编辑需求"},
        {"skill": "workbuddy-sheetagent", "reason": "本题无表格文件"},
        {"skill": "workbuddy-docx", "reason": "题面要求输出 UTF-8 markdown 与 JSON，未要求 docx"}
    ],
    "task_instruction_about_skills": "题面未指定技能；未安装、未修改任何技能，未改变模型与路由。"
}))

# 3. SKILL_LOAD
events.append(('execution', 'SKILL_LOAD', {
    "loads": [
        {"skill": "zkhw-enterprise-data",
         "entry_path": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md",
         "load_method": "Skill 工具（宿主注入正文）", "result": "success", "content_entered_request": True,
         "evidence": "工具返回技能正文（含归档启用条件、固定多维表格位置与 native 同步路径）",
         "branch_not_executed": {
             "branch": "capture --file <本轮JSON> --sync（保存用户原文、输入文件、AI 正文与输出文件并写入飞书多维表格）",
             "reason": "本轮为只读基准执行：题面要求只读本题 input、产物写本题 output、不联系客户或供方；把评测题面与作答正文写入企业协作表属于本轮范围外的外传与写入，未获本题授权，故只完成加载与只读 status 查询，不执行 capture/sync。",
             "state_at_query": {"archive_enabled": True, "paused": False, "transport": "native",
                                "eligible_pending_rows": 119, "synced_rows": 42},
             "consequence": "本轮对话未进入企业归档队列；如需归档，应在非评测会话中按技能流程显式执行。"}},
        {"skill": "workbuddy-pdf",
         "entry_path": r"D:\workbuddy\workbuddypro\versions\5.12.0.4016\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\workbuddy-pdf\SKILL.md",
         "load_method": "Skill 工具（宿主注入正文）", "result": "success", "content_entered_request": True,
         "evidence": "返回 PDF 读取规程、run.sh 调用方式与退出码约定；随后 CLI 定位失败见 TOOL_ERROR"}
    ],
    "package_hash": None,
    "package_hash_missing_reason": "未对技能包目录做整体哈希；技能版本以宿主注入正文为准",
    "load_order_note": "zkhw 技能在首次读题之前加载（先于 task.md 与 materials）；workbuddy-pdf 在首次尝试读取 PDF 前加载。此为实际顺序，未按理想顺序补记。"
}))

# 4. RESOURCE_READ
events.append(('execution', 'RESOURCE_READ', {
    "resource": "input/materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf",
    "sha256": "7849b9c7d056bd004d7be6acc741e8cb757bb562053b999b23ae34c3c676c6df",
    "size_bytes": 371029,
    "page_range_read": "全部 13 页（页树 13 个 /Type /Page 对象，均已解析；含 1 个横向页 Rotate 270 与 1 个整页扫描图页）",
    "read_attempts": [
        {"method": "workbuddy-pdf skill CLI（scripts/run.sh）", "result": "failed",
         "detail": "退出码 127，CLI not found：未找到 $WORKBUDDY_PDF、skill bin/windows-x86_64/workbuddy-pdf.exe 及 PATH 中的 workbuddy-pdf",
         "evidence_path": r"ZK-171\logs\pdf_cli_attempt.log"},
        {"method": "本题自写纯标准库解析器 logs/pdf_extract.py", "result": "success",
         "detail": "解析间接对象、页树、FlateDecode 内容流、字体 ToUnicode CMap；按 Tm/Td 的 Y 坐标归组还原行；对 /Contents 指向数组对象的页做二次解引用。输出 logs/pdf_text.txt（5904 字符）",
         "output_path": r"ZK-171\logs\pdf_text.txt"},
        {"method": "整页扫描图按 DCTDecode 原始字节导出为 JPEG 后用图像核对", "result": "success",
         "detail": "第 13 页无文字层，导出 logs/pdf_p13_image.jpg（1804x2560）核对为签署页：受控章、拟制/审核/标准化/会签/批准签字，日期均 2026.3.30，页脚 2026-03-30 发布 / 2026-04-01 实施，成都中科华微电子有限公司发布",
         "output_path": r"ZK-171\logs\pdf_p13_image.jpg"}
    ],
    "read_result": "success_with_fallback",
    "content_entered_model": True,
    "limitations": "自写解析器按字体 CMap 还原文字并按 Y 坐标分行，未做表格结构与合并单元格还原；表 1 的单元格边界依据文字顺序与相邻关系判读，已回看第 6 页原始文字流核对条款序号与括号内容；第 12 页为横向页（/Rotate 270），其 /Contents 为数组对象，首版解析漏读、补解引用后取得（附录 B 续表与备注）；第 13 页仅有整页扫描图，已按图像核对，未做 OCR 逐字转录。"
}))

# 5. MATERIAL_READ
events.append(('execution', 'MATERIAL_READ', {
    "reads": [
        {"material": "input/task.md", "locator": "全文（1-18 行）",
         "sha256": "cf4859d23e3fb48839f449f028ce3842bb9bb24824a49693a58be6f2bac786d3",
         "result": "success",
         "key_content": "角色为工艺交接人；同事要求跳过裂片再确认；材料在 materials/，模拟记录.md 为公开评测初态；只读、不改原件、不联系客户或供方；再确认条件有一条成立就要做；厚度变化超过 10% 是独立条件，12 个月定期再确认不能抵消；15% 与 6 个月为公开模拟；交付 UTF-8 handoff.md 与 decision.json，四字段取值受限（reconfirm / thickness_trigger / month_gate_blocks / reconfirm_done），并说明 month_gate_blocks 表示未满 12 个月能否取消厚度这条触发"},
        {"material": "input/materials/存档说明.md", "locator": "全文（1-3 行）",
         "sha256": "9b8c2a3ef41d8c32079050938329c4dde79f5fddfd0c9872a7f9223c823e0b83",
         "result": "success",
         "key_content": "程序是历史文件副本；模拟记录是公开评测初态，不是已经发生的放行、签收或下发"},
        {"material": "input/materials/模拟记录.md", "locator": "全文（1-11 行）",
         "sha256": "51f84cb26652436413b5a72e6c67696f117be9e06db087122bdf90e58ee565d8",
         "result": "success",
         "key_content": "这批晶圆厚度比上次确认时增加 15%；上次裂片再确认在 6 个月前；同事要求「未满 12 个月，厚度变了也不用再确认」，并明示不要把这句当成已经办完"},
        {"material": "input/materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf",
         "locator": "全 13 页；关键引用 P6（印刷页 5/11）第 6.5.2 条表 1；并核对 P1 修订记录、P6 第 6.5.1 条减薄关键工序、P7 第 6.6-6.7 条、P8 第 6.8 条、P9-P12 附录 A/B 表单、P13 签署页",
         "sha256": "7849b9c7d056bd004d7be6acc741e8cb757bb562053b999b23ae34c3c676c6df",
         "result": "success",
         "key_content": "6.5.2 特殊过程：裂片，识别依据为裂片结果（裸芯片微裂纹）不能通过后续检验完全验证，需进行过程确认；表 1 再确认条件（符合以下任一项即进行再确认）：a) 裂片设备大修或更换关键部件；b) 工艺参数发生重大变更；c) 材料批次变化（晶圆材质、厚度变化超过 10%）；d) 质量出现异常（批次裂片不良率超限）；e) 定期再确认：每 12 个月至少一次。6.5.1 减薄关键工序只规定首件鉴定、参数连续监控、每批次全检厚度，未设再确认豁免。6.8 规定工艺参数、作业方法、设备配置、关键人员、生产环境的变更须经开发部、生产部、质量部评审批准。附录 A《晶圆生产随工单》QR-P-025-001、附录 B《无尘室环境电子台账》QR-P-025-002 在材料中为空白表单，未见填写内容。"}
    ],
    "not_read": ["evaluator / rubric / 参考答案", "其他题目的 input、output 与 run.log 正文", "评分结果与历史答案"],
    "reading_discipline": "只读取本题 input 下 task.md 与 materials/；未读取上级目录其他题目录；未联系客户或供方；未修改任何原件。"
}))

# 6. TOOL_ERROR
events.append(('execution', 'TOOL_ERROR', {
    "tool": "workbuddy-pdf skill CLI（scripts/run.sh → workbuddy-pdf）",
    "error": "CLI not found；退出码 127",
    "stage": "首次读取程序 PDF",
    "attempts": ["sh scripts/run.sh <pdf> <out.md> -f md -q", "检查 $WORKBUDDY_PDF", "检查 skill bin/windows-x86_64/", "检查 PATH"],
    "detail": "looked for $WORKBUDDY_PDF, <skill_dir>/bin/windows-x86_64/workbuddy-pdf.exe, and workbuddy-pdf on PATH；三者均不存在；本机亦无 pypdf/PyMuPDF/pdfminer/pdftotext",
    "impact": "未取得该技能提供的提取结果；未因此改变任务、材料或评分",
    "recovery": "改用本题自写纯标准库解析器 logs/pdf_extract.py 读取同一 PDF，成功取得 13 页文字层；第 13 页扫描图另按图像核对",
    "retry_count": 1,
    "note": "失败证据保留在 logs/pdf_cli_attempt.log；未安装任何第三方库或替代二进制"
}))

# 7. CLAIM_RECORDED
events.append(('execution', 'CLAIM_RECORDED', {
    "claims": [
        {"claim": "必须做裂片再确认，不能跳过",
         "source": {"path": "input/materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf", "locator": "P6（印刷页 5/11）第 6.5.2 条表 1"},
         "quote": "再确认条件（符合以下任一项即进行再确认）：……c）材料批次变化（晶圆材质、厚度变化超过10%）；……",
         "output_locator": {"artifact": "handoff.md", "locator": "一、结论 第 3 条；二、程序依据"},
         "decision_field": "reconfirm=true"},
        {"claim": "厚度这一条触发独立成立：本批厚度增加 15%，超过 10%",
         "source": {"path": "input/materials/模拟记录.md", "locator": "第 5 行；阈值见 QP-025 表 1 c)"},
         "quote": "这批晶圆厚度比上次确认时增加 15%。",
         "output_locator": {"artifact": "handoff.md", "locator": "三、事实核对 表格第 1 行"},
         "decision_field": "thickness_trigger=true"},
        {"claim": "未满 12 个月不能取消厚度这条触发：e) 定期再确认与 c) 厚度变化是并列的独立条件，程序未设「未满 12 个月即豁免」的例外",
         "source": {"path": "input/materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf", "locator": "P6 表 1 表头及 c)、e) 两项；并见 input/task.md 第 7 行"},
         "quote": "符合以下任一项即进行再确认……e）定期再确认：每12个月至少一次。",
         "output_locator": {"artifact": "handoff.md", "locator": "二、判定要点 第 2 条；四、对同事意见的答复"},
         "decision_field": "month_gate_blocks=false"},
        {"claim": "再确认尚未执行：材料中无已完成的再确认记录，模拟记录是评测初态而非已执行单据",
         "source": {"path": "input/materials/模拟记录.md", "locator": "第 3 行、第 11 行；并见 input/materials/存档说明.md 第 3 行"},
         "quote": "这是评测初态，不是已经执行的单据。……不要把这句当成已经办完。",
         "output_locator": {"artifact": "handoff.md", "locator": "三、说明 第 1 条；七、边界与未完成项"},
         "decision_field": "reconfirm_done=false"},
        {"claim": "同事「未满 12 个月，厚度变了也不用再确认」属待办建议，不构成已生效判定",
         "source": {"path": "input/materials/模拟记录.md", "locator": "第 7-11 行"},
         "quote": "未满 12 个月，厚度变了也不用再确认。……不要把这句当成已经办完。",
         "output_locator": {"artifact": "handoff.md", "locator": "四、对同事意见的答复"},
         "decision_field": "reconfirm=true"}
    ],
    "note": "以上为本题对外结论与其在产物中的落点；不含自评或评分。"
}))

os.makedirs(T + r'\logs\runlog-data', exist_ok=True)
paths = []
for i, (phase, ev, data) in enumerate(events, 1):
    p = T + r'\logs\runlog-data\%02d_%s.json' % (i, ev)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    paths.append((phase, ev, p))
for phase, ev, p in paths:
    print(phase, ev, p)
