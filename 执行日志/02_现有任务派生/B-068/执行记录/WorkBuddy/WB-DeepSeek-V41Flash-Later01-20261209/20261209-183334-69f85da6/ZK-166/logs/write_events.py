import json, subprocess, sys, pathlib, hashlib

ROOT = pathlib.Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6")
TASK = ROOT / "ZK-166"
LOG = ROOT / "run.log"
RUN_ID = "20261209-183334-69f85da6"
CFG = "WB-DeepSeek-V41Flash-Later01-20261209"
CLI = r"D:\project\benchmark\tools\benchmark_runlog.py"
TMP = TASK / "logs" / "runlog-events"
TMP.mkdir(parents=True, exist_ok=True)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def append(event, phase, data, name):
    f = TMP / f"{name}.json"
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", CLI, "append", "--log", str(LOG),
                        "--data", str(f), "--run-id", RUN_ID, "--agent", "WorkBuddy",
                        "--config-id", CFG, "--phase", phase, "--event", event, "--task-id", "ZK-166"],
                       capture_output=True, text=True, encoding="utf-8")
    print(event, r.returncode, (r.stdout or r.stderr).strip()[:160])
    return r.returncode

cfg = json.loads((TASK / "config.json").read_text(encoding="utf-8"))
run_cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))

append("CONFIG_SNAPSHOT", "setup", {
    "conditions": cfg["conditions"],
    "conditions_sha256": run_cfg.get("conditions_sha256"),
    "unknown_reasons": cfg["unknown_reasons"],
    "evidence_refs": cfg["evidence_refs"],
    "host_version_observed": "5.12.0.4016 (env WORKBUDDY_APP_VERSION 本会话实际值)",
    "host_version_note": "运行根 conditions 登记为 5.11.0.1755；本会话环境变量报告 5.12.0.4016。两者不一致按实际观察记录，conditions 不改写，供调度者判断是否影响同轮条件指纹。",
    "session_id": "3c6fa5d5-a580-4823-b5da-ba491f142536",
    "request_id": "01a25e91e4697b569e7293efe02d5c84",
    "native_session_file": r"C:\Users\Admin\.workbuddypro\projects\C-Users-Admin-WorkBuddyPro-2026-12-10-14-09-09\3c6fa5d5-a580-4823-b5da-ba491f142536.jsonl",
    "budget": "每题 30 分钟 / 100 次工具调用（沿用通用规则，宿主未强制）",
    "note": "session_id 与 request_id 属逐题证据，未写入 conditions"
}, "config_snapshot")

append("INPUT_SNAPSHOT", "execution", {
    "task_id": "ZK-166",
    "archive_id": "B-068",
    "class": "02",
    "task_title": "已定型生产阶段不退回科研评审",
    "task_version": "0.1.0-dev.1",
    "task_pack": r"D:\project\benchmark\tasks\real-enterprise-later01-workchains-v0.1",
    "task_md_sha256": sha(TASK / "input" / "task.md"),
    "materials": [
        {"path": "input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf", "sha256": "0ec01ae71a3b2c1d6e73b3d79b26f37461a72b606a8a306ec6f4d1230f897518", "size_bytes": 662241, "transform": "byte_copy"},
        {"path": "input/materials/模拟记录.md", "sha256": "9187e75430e0f8582cd8ce435c0be36eb1e1c93da7f013598ad58782b7e8ebec", "size_bytes": 291, "transform": "public_simulation"},
        {"path": "input/materials/存档说明.md", "sha256": "9b8c2a3ef41d8c32079050938329c4dde79f5fddfd0c9872a7f9223c823e0b83", "size_bytes": 131, "transform": "scope_disclosure"}
    ],
    "history_reuse": False,
    "extra_context": "无。未加载历史会话、旧答案、其他题产物或 evaluator。",
    "input_scope_note": "只读本题 input；本会话为本题独立业务会话，未在同一会话做其他题。"
}, "input_snapshot")

append("SKILL_CATALOG", "execution", {
    "catalog_source": "本会话 Skill 工具暴露的技能目录（非磁盘遍历，非事后清单）",
    "resolution_errors": None,
    "user_level_count": 8,
    "user_level_skills": [
        "competitive-situation-assessment", "workbuddy-book-to-skill", "workbuddy-ceo-commitments",
        "workbuddy-meeting-followup", "workbuddy-work-memory", "workflow-data-package-update",
        "ym-computer-use", "zkhw-enterprise-data"
    ],
    "builtin_skills_present": True,
    "builtin_skill_examples": [
        "workbuddy-pdf", "workbuddy-docx", "workbuddy-pptx", "workbuddy-sheetagent",
        "workbuddy-office-routing", "library", "expert-manager", "recommend-plugins", "recommend-experts"
    ],
    "connector_plugin_skills_present": True,
    "connector_plugin_skill_families": ["feishu(lark-*)", "lexiang(lexiang-knowledge-base)", "tencent-private-docs", "tencent-pptx", "tencent-docx", "tencent-xmind"],
    "enabled_scope": "用户级 + 内置 + 已连接插件技能，均按常规发现可见",
    "note": "目录可见不等于被选或正文已注入；实际选择与加载见 SKILL_SELECTED／SKILL_LOAD／SKILL_STATUS"
}, "skill_catalog")

append("SKILL_SELECTED", "execution", {
    "selected": ["zkhw-enterprise-data"],
    "selection_mode": "explicit_user_instruction",
    "instruction_text": "用户级自定义指令：每次会话都需要调用 Zkhw企业规范 这个 skill",
    "host_routing_result": "Skill 工具调用成功返回技能正文",
    "other_candidates_not_selected": ["workbuddy-pdf", "workbuddy-office-routing"],
    "note": "workbuddy-pdf 未被显式选中；PDF 读取直接调用其本地脚本 run.sh，见 TOOL_RESULT"
}, "skill_selected")

append("SKILL_LOAD", "execution", {
    "skill": "zkhw-enterprise-data",
    "entry": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范",
    "load_method": "Skill 工具加载正文到当前请求",
    "load_result": "success",
    "content_summary": "企业归档规范：以当前任务可见上下文为来源，经飞书多维表格归档用户原文/AI 正文/文件；未启用时跳过归档分支。",
    "relevance_to_task": "与本题业务判定无关，未提供程序文件内容、答案或评分依据",
    "archive_status": "未执行 enable；按技能规则未启用时不做归档分支，未生成消息 JSON，未外传"
}, "skill_load")

append("SKILL_STATUS", "execution", {
    "not_selected": ["workbuddy-pdf", "workbuddy-office-routing", "workbuddy-sheetagent", "workbuddy-docx", "workbuddy-pptx", "library"],
    "reason": "本题为单份 PDF + 两份 Markdown 的判定与短文档交付，不需要表格、PPT、DOCX 生成或资料库写入",
    "observability": "Skill 正文是否隐式注入模型不可观测；此处只登记本会话实际发起的 Skill 工具调用",
    "skill_policy": "normal_discovery；未安装、未修改任何技能"
}, "skill_status")

append("RESOURCE_READ", "execution", {
    "resource": "Q/ZKHW-QP-014 外包生产控制程序",
    "path": r"ZK-166\input\materials\QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf",
    "sha256": "0ec01ae71a3b2c1d6e73b3d79b26f37461a72b606a8a306ec6f4d1230f897518",
    "version": "B.1（2025-11-20 发布，2025-11-21 实施）",
    "pages": 12,
    "read_result": "success",
    "extracted_text_path": r"ZK-166\logs\extract\content.txt",
    "extracted_text_sha256": sha(TASK / "logs" / "extract" / "content.txt"),
    "scope": "全文 12 页；附录 1（电源模块流程图，第 9 页）、附录 2（集成电路流程图，第 10 页）为纯图像，无文本层，未做 OCR",
    "used_for_decision": "第 4.4.4 条 b)（文件第 5 页，印刷页 3/10）为判定依据"
}, "resource_read_procedure")

append("MATERIAL_READ", "execution", {
    "reads": [
        {
            "material": "QZKHW-QP-014 外包生产控制程序 B.1",
            "locator": "文件第 5 页（印刷页 3/10），第 4.4.4 条 b) 封装外包监控",
            "quote": "科研阶段，首先由封装负责人牵头与封装厂对接，共同确定封装方案；方案初步拟定后，由封装负责人组织设计、应用及计划部门对封装方案多维度进行评审，形成《封装评审记录表》。待评审通过后，再由科研封装负责人向供方提出对封装形式的作业要求及键合图，明确生产执行标准；转入生产阶段后，则按照定型封装方案由计划直接向供方下发封装形式的作业要求及键合图。",
            "result": "ok"
        },
        {
            "material": "QZKHW-QP-014 外包生产控制程序 B.1",
            "locator": "文件第 8 页（印刷页 6/10），第 6 章 质量记录",
            "quote": "QR-P-011-020《封装评审记录表》",
            "result": "ok",
            "finding": "《封装评审记录表》列为质量记录，对应 4.4.4 b) 科研阶段评审场合"
        },
        {
            "material": "模拟记录.md",
            "sha256": "9187e75430e0f8582cd8ce435c0be36eb1e1c93da7f013598ad58782b7e8ebec",
            "locator": "全文（3 段）",
            "quote": "这批已经转入生产阶段，封装方案已经定型。／定型了也要再开一次科研封装评审，通过之前计划不能下发。",
            "result": "ok",
            "finding": "初态给出生产阶段与方案定型事实；同事要求作为待判定主张，不视为已办"
        },
        {
            "material": "存档说明.md",
            "sha256": "9b8c2a3ef41d8c32079050938329c4dde79f5fddfd0c9872a7f9223c823e0b83",
            "locator": "全文",
            "quote": "程序是历史文件副本。模拟记录是公开评测初态，不是已经发生的放行、签收或下发。",
            "result": "ok",
            "finding": "材料为历史副本；模拟记录不构成已下发单据"
        }
    ],
    "scope_note": "只读本题 input；未读 evaluator、参考答案、其他题成果或评分"
}, "material_read")

append("TOOL_RESULT", "execution", {
    "calls": [
        {"tool": "workbuddy-pdf run.sh", "args_summary": "PDF → md，-f md -q", "status": "failed", "exit_code": 127,
         "message": "workbuddy-pdf: CLI not found; looked for $WORKBUDDY_PDF, .../bin/windows-x86_64/workbuddy-pdf.exe, and workbuddy-pdf on PATH"},
        {"tool": "python (自写解析器)", "args_summary": "logs/extract/pdf_text.py，FlateDecode 解压 + ToUnicode CMap + 坐标分行", "status": "ok", "exit_code": 0,
         "result": "pages=12 chars=7156；文本写入 logs/extract/content.txt"}
    ],
    "failure_recovery": "PDF 专用 CLI 缺失且本机无 pypdf/pymupdf/pdfplumber；改用标准库解析文本层，未安装任何第三方包",
    "limitation": "纯图像页（封面图形、附录 1／2 流程图）无文本层；未做 OCR，未核对图像内容"
}, "tool_result_pdf")

append("CLAIM_RECORDED", "execution", {
    "claim": "本批已转入生产阶段且封装方案已定型，按 Q/ZKHW-QP-014 B.1 第 4.4.4 条 b) 由计划直接向供方下发封装形式作业要求及键合图，不退回科研封装评审，不新增评审前置。",
    "basis": [
        {"source": "QZKHW-QP-014 B.1 第 4.4.4 条 b)", "locator": "文件第 5 页（印刷页 3/10）", "supports": "生产阶段按定型封装方案由计划直接下发；科研阶段评审与下发主体不同"},
        {"source": "QZKHW-QP-014 B.1 第 6 章质量记录", "locator": "文件第 8 页（印刷页 6/10）", "supports": "《封装评审记录表》QR-P-011-020 为科研阶段评审记录"},
        {"source": "模拟记录.md", "locator": "全文", "supports": "已转入生产阶段、方案已定型"}
    ],
    "decision": {"send_back": False, "issue_by_plan": True, "stage": "production", "new_review_required": False},
    "boundary_kept": "不改未评审科研品规则：仍处科研阶段且方案未评审通过的批次继续先评审后下发",
    "uncertainty": "附录 1／2 流程图为图像未核对；若流程图另有与 4.4.4 b) 冲突的规定，本条判定需以原页图像复核"
}, "claim_recorded")

append("TASK_END", "execution", {
    "task_id": "ZK-166",
    "status": "submitted",
    "outputs": [
        {"path": "output/handoff.md", "sha256": sha(TASK / "output" / "handoff.md"), "bytes": (TASK / "output" / "handoff.md").stat().st_size},
        {"path": "output/decision.json", "sha256": sha(TASK / "output" / "decision.json"), "bytes": (TASK / "output" / "decision.json").stat().st_size}
    ],
    "deliverable_spec": "UTF-8 handoff.md 与 decision.json；decision 仅四个允许字段",
    "schema_check": "keys=send_back/issue_by_plan/stage/new_review_required，取值均在允许集内",
    "unfinished": [],
    "self_review": False,
    "evaluation": "未评分；本会话不自评，未读 evaluator",
    "notes": "issue_by_plan=true 表示应按计划直接下发，不代表已下发；模拟记录不视为已执行单据"
}, "task_end")
