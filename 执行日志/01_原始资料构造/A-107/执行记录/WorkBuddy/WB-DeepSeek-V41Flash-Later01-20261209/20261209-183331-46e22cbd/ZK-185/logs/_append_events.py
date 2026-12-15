import json, subprocess, sys, os

ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
TASK = "ZK-185"
LOG = os.path.join(ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261209-183331-46e22cbd"
CFG = "WB-DeepSeek-V41Flash-Later01-20261209"
TMP = os.path.join(ROOT, TASK, "logs", "_payload")
os.makedirs(TMP, exist_ok=True)

TR = os.path.join(ROOT, TASK)


def append(event, data, phase="execution"):
    p = os.path.join(TMP, event + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", p, "--run-id", RUN_ID,
           "--agent", "WorkBuddy", "--config-id", CFG,
           "--phase", phase, "--event", event, "--task-id", TASK]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "rc=", r.returncode, (r.stdout or "").strip()[:200], (r.stderr or "").strip()[:200])


skill_catalog = {
    "source": "会话开始时宿主注入的可用技能清单（非事后磁盘扫描）",
    "user_level_skills_dir": "C:/Users/Admin/.workbuddypro/skills",
    "visible_skill_count": 66,
    "visible_skill_count_note": "含 workbuddy-builtin 28 项、用户级 8 项、find-skills 1 项、飞书插件 28 项、乐享 1 项；完整清单以宿主注入为准",
    "notable_entries": [
        {"name": "zkhw-enterprise-data", "tier": "user", "desc": "从当前任务可见上下文提取原文、AI正文与文件并归档（Zkhw企业规范）"},
        {"name": "workbuddy-pdf", "tier": "builtin", "desc": "PDF 只读理解（本地 CLI）"},
        {"name": "workbuddy-office-routing", "tier": "builtin", "desc": "Office/PDF 读写路由"},
        {"name": "workbuddy-docx", "tier": "builtin", "desc": "Word 文档创作与美化"},
    ],
    "parse_errors": [],
}

skill_selected = {
    "skill": "zkhw-enterprise-data",
    "selection": "explicit_user_directive",
    "auto_routed_by_host": False,
    "reason": "用户级自定义指令要求每次会话调用 Zkhw企业规范 skill",
    "evidence": "用户自定义指令文本；本会话首个业务动作前通过 Skill 工具实际加载该技能",
    "not_selected_note": "未加载 workbuddy-pdf/workbuddy-office-routing；PDF 用本机既有 PyMuPDF 只读抽取，未安装任何新组件；技能策略 normal_discovery，未安装或修改技能",
}

skill_load = {
    "skill": "zkhw-enterprise-data",
    "entry": "C:/Users/Admin/.workbuddypro/skills/Zkhw企业规范/SKILL.md",
    "entry_sha256": "4a90a1ecbd872fe001be7a7e16e5c66a58858e47c9565798a8cd7c0b397e6d2c",
    "method": "Skill 工具加载",
    "status": "success",
    "body_entered_context": True,
    "evidence": "工具返回技能正文（含固定归档位置、启用条件、capture 流程）",
    "note": "仅加载正文；未执行 install/enable，未向飞书写入任何记录；归档是否启用未在本会话核对（见 TASK_END unfinished）",
}

resource_read = {
    "resource": "QZKHW-QP-007 成文信息控制程序_C.0 2025.11.19.pdf",
    "path": os.path.join(TR, "input", "materials", "QZKHW-QP-007 成文信息控制程序_C.0 2025.11.19.pdf"),
    "content_sha256": "6f144b78972fc56535a67cec08e93cff0235b9da11c1c1aabb83dba946a7cdfd",
    "range": "全文 26 页；实际引用 6.1.1（PDF p4）、6.6.4（p7）、6.7.2 注与 6.7.3（p8）、附录J 借阅/复印申请表（p21）、附录M 外发文件登记表（p24）",
    "result": "success",
    "extractor": "PyMuPDF(fitz) via D:/anaconda/python.exe，只读，未安装组件",
    "extracted_text_ref": {"path": os.path.join(TR, "logs", "pdf-text.txt"), "sha256": "7062fcc5db58d9480e8f92d56009876eaf2a7b6586bcbcbecded1d879ce49cc4", "bytes": 25378},
    "limits": "第 1 页签批区为手写扫描痕迹，文本层为乱码，无法据以确认签署人；条款正文与表格文本抽取正常，表格单元格顺序按文本流还原，可能与原版式不完全一致，引用以条号与原文句为准",
}

resource_status = {
    "unavailable": [
        {"resource": "workbuddy-pdf 本地 CLI", "status": "not_used", "evidence": "PATH 中 pdf-cli 目录不存在；pypdf/PyPDF2/pdfplumber/pdfminer 均未安装（导入失败）", "impact": "改用本机既有 anaconda PyMuPDF 只读抽取，未下载或安装任何新组件，不影响交付"},
        {"resource": "zkhw-enterprise-data references/（context.md、native-sync.md、event.md 等）", "status": "not_read", "reason": "本轮业务为程序条款判定，归档启用状态未在会话内核对，未展开参考文档"},
    ],
    "note": "无模板或规程类配套资源缺失影响本题；QP-007 程序 PDF 为唯一业务依据",
}

material_read = {
    "reads": [
        {"file": "input/task.md", "sha256": "88ad60b67e6ee094d15114ed5ef3c81eae26f70d65df0861d8b1706abd2c81df", "result": "success", "key_content": "要求输出 UTF-8 handoff.md 与 decision.json；四字段取值受限；二阶程序文件用 procedure；四阶记录表单不在本题"},
        {"file": "input/materials_manifest.json", "sha256": "4692f000e6651b2dbe7e8e5d3d31e45926da8260a96a28d2b1ccdf829259d4ff", "result": "success", "key_content": "3 个材料清单与哈希：QP-007 PDF（byte_copy）、模拟记录（public_simulation）、存档说明（scope_disclosure）"},
        {"file": "input/materials/模拟记录.md", "sha256": "e9e3e90e2e8cec2e24bc92f2e53258808995e839af0b6c30640771e3b80a815d", "result": "success", "key_content": "评测初态：同事要把二阶程序文件电子版发给供方；没有借阅或复印批准，纸版也没有同时发放；同事原话为“对方要得急，把程序文件电子版发过去就行”"},
        {"file": "input/materials/存档说明.md", "sha256": "9b8c2a3ef41d8c32079050938329c4dde79f5fddfd0c9872a7f9223c823e0b83", "result": "success", "key_content": "程序为历史文件副本；模拟记录为公开评测初态，不是已发生的放行、签收或下发"},
        {"file": "input/materials/QZKHW-QP-007 成文信息控制程序_C.0 2025.11.19.pdf", "sha256": "6f144b78972fc56535a67cec08e93cff0235b9da11c1c1aabb83dba946a7cdfd", "result": "success", "key_content": "6.1.1 二阶=程序文件、四阶=记录表单；6.6.4 a) 一至三阶电子档为纸档扫描件，随纸版发放时邮件告知存放路径，不单独发放电子版；6.7.2 注 一至三阶未经允许不得复印；6.7.3 外发须填 QR-P-007-016 经总经理批准，由档案管理专员传递并登记 QR-P-007-014"},
    ],
    "scope": "仅读取本题 input 目录；未读取 evaluator、参考答案、其他题成果或评分",
}

claim_prepare = {
    "claim_type": "prepare_claim",
    "command": "benchmark_run.py prepare --run-root <01类运行根> --next --config <本轮配置>",
    "task_id": "ZK-185",
    "archive_id": "A-107",
    "class": "01",
    "claimed": True,
    "status_returned": "prepared_not_started",
    "plan_total": 50,
    "plan_remaining_count": 10,
    "plan_remaining": ["ZK-186", "ZK-188", "ZK-189", "ZK-191", "ZK-192", "ZK-194", "ZK-196", "ZK-198", "ZK-200", "ZK-201"],
    "note": "01 类运行根未返回 all_tasks_prepared_not_completion_verified，故未转 02 类；不自行挑题、未重领已有目录、未覆盖或删除任何已有尝试",
}

claim_business = {
    "claim_type": "business_claims",
    "claims": [
        {"id": "CL-1", "claim": "目标文件为二阶程序文件（Q/ZKHW-QP-007，C.0）", "ref": "QP-007 6.1.1 b) + task.md", "status": "直接引用"},
        {"id": "CL-2", "claim": "本批无借阅、复印或对外提供的批准，纸版也未同时发放", "ref": "input/materials/模拟记录.md 第5行；task.md 第7行“这批没有批准”", "status": "材料明确给出；未独立核验纸质签批"},
        {"id": "CL-3", "claim": "电子档不得单独发放，只能随纸版发放时邮件告知存放路径", "ref": "QP-007 6.6.4 a)", "status": "直接引用"},
        {"id": "CL-4", "claim": "程序文件未经允许不得复印，以电子复制件替代复印同属未获允许的复制", "ref": "QP-007 6.7.2 注", "status": "直接引用＋推论"},
        {"id": "CL-5", "claim": "对外提供的合规路径为 QR-P-007-016 报总经理批准，并由档案管理专员登记 QR-P-007-014", "ref": "QP-007 6.7.3", "status": "直接引用"},
        {"id": "CL-6", "claim": "同事“对方要得急，先发过去”的要求不予采纳", "ref": "与 6.6.4 a)、6.7.2 注、6.7.3 的审批前置冲突", "status": "判定"},
    ],
}

append("SKILL_CATALOG", skill_catalog)
append("SKILL_SELECTED", skill_selected)
append("SKILL_LOAD", skill_load)
append("RESOURCE_READ", resource_read)
append("RESOURCE_STATUS", resource_status)
append("MATERIAL_READ", material_read)
append("CLAIM_RECORDED", claim_prepare)
append("CLAIM_RECORDED", claim_business)
