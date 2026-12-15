# -*- coding: utf-8 -*-
"""生成 ZK-184 九环节补充事件的数据文件（不写 run.log，仅准备 --data 内容）。"""
import json
import os

B = r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-184"
E = os.path.join(B, "logs", "events")
os.makedirs(E, exist_ok=True)

with open(os.path.join(E, "_hashes.json"), encoding="utf-8") as f:
    H = json.load(f)

skills = [
    "competitive-situation-assessment", "workbuddy-book-to-skill", "workbuddy-ceo-commitments",
    "workbuddy-meeting-followup", "workbuddy-work-memory", "workflow-data-package-update",
    "ym-computer-use", "zkhw-enterprise-data",
    "buddy-image-processing", "buddy-multimodal-generation", "expert-manager",
    "geo-map-compliance-guard", "library", "marketplace-skill-installer",
    "mini-program-development", "plugin-creator", "recommend-experts", "recommend-plugins",
    "skill-creator", "wecom-media-upload", "wecom-wedrive-reference",
    "workbuddy-finance-skill", "workbuddy-local-office-edit", "workbuddy-office-routing",
    "workbuddy-pdf", "weixinpay-feedback", "weixinpay-pay", "weixinpay-register",
    "tencent-private-docs", "tencent-pptx", "tencent-docx", "workbuddy-sheetagent",
    "workbuddy-pptx", "workbuddy-docx", "tdoc-orchestrator", "tencent-xmind",
    "find-skills",
    "lark-approval", "lark-apps", "lark-attendance", "lark-base", "lark-calendar",
    "lark-contact", "lark-doc", "lark-drive", "lark-event", "lark-im", "lark-mail",
    "lark-markdown", "lark-meeting", "lark-minutes", "lark-note", "lark-okr",
    "lark-openapi-explorer", "lark-shared", "lark-sheets", "lark-skill-maker",
    "lark-slides", "lark-task", "lark-vc-agent", "lark-vc", "lark-whiteboard",
    "lark-wiki", "lark-workflow-meeting-summary", "lark-workflow-standup-report",
    "lexiang-knowledge-base",
]

events = {}

events["SKILL_CATALOG"] = {
    "catalog_source": "本会话系统提示中的技能目录（session skill list）",
    "visible_skill_count": len(skills),
    "visible_skill_names": skills,
    "description_and_trigger": "仅名称与部分触发词可见；逐项 description 未在本会话工具返回中完整暴露",
    "version": None,
    "package_hash": None,
    "missing_reason": "宿主未在会话内暴露技能版本号与包哈希；无法从目录存在推断当时实际可加载",
    "parse_errors": [],
    "scope_note": "用户级 C:/Users/Admin/.workbuddypro/skills、内置 workbuddy-builtin、连接器插件缓存、find-skills 目录；目录可见不等于被选或被加载",
}

events["SKILL_SELECTED"] = {
    "explicit_specification": True,
    "selection_events": [
        {
            "skill": "zkhw-enterprise-data",
            "selected": True,
            "route": "用户级自定义指令要求每轮会话加载 Zkhw企业规范；本会话首个业务动作前显式加载",
            "evidence": "Skill 工具调用返回技能正文；config conditions.skill_policy_note 亦登记该要求",
        },
        {
            "skill": "workbuddy-pdf",
            "selected": True,
            "route": "自主选择：需读取 input/materials 下 12 页程序 PDF",
            "evidence": "Skill 工具调用返回 workbuddy-pdf 正文",
        },
    ],
    "host_routing_result": "两次均为显式点名加载，未观察到宿主自动路由改写",
    "note": "未选择其他技能；技能策略为 normal_discovery，未安装或修改任何技能",
}

events["SKILL_LOAD"] = {
    "loads": [
        {
            "skill": "zkhw-enterprise-data",
            "entry": r"C:/Users/Admin/.workbuddypro/skills/Zkhw企业规范/SKILL.md",
            "method": "Skill 工具加载",
            "status": "success",
            "body_entered_request": True,
            "evidence": "工具返回技能正文；随后执行 scripts/archive.py status 读取启用状态",
        },
        {
            "skill": "workbuddy-pdf",
            "entry": r"D:/workbuddy/workbuddypro/versions/5.12.0.4016/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/workbuddy-pdf/SKILL.md",
            "method": "Skill 工具加载",
            "status": "success",
            "body_entered_request": True,
            "evidence": "工具返回技能正文（含 run.sh / run.ps1 调用约定）",
        },
    ],
    "entry_hash": None,
    "missing_reason": "未对技能入口文件单独计算哈希；加载成功以工具返回正文为准，未验证正文是否被宿主截断",
}

events["RESOURCE_READ"] = {
    "reads": [
        {
            "resource": "QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf",
            "path": r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-184/input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf",
            "range": "全文 12 页（第 3-8 页为第 4 章工作程序，含 4.5.1 h)）",
            "content_sha256": "0ec01ae71a3b2c1d6e73b3d79b26f37461a72b606a8a306ec6f4d1230f897518",
            "result": "success",
            "extractor": "PyMuPDF(fitz) via D:/anaconda/python.exe",
            "extracted_text_ref": {
                "path": r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-184/logs/pdf-text.txt",
                "sha256": H["logs/pdf-text.txt"],
                "chars": 7498,
            },
            "note": "第 1 页签批区为手写扫描痕迹，文本层乱码；条款正文（第 3-8 页）抽取正常",
        }
    ],
}

events["RESOURCE_STATUS"] = {
    "unavailable": [
        {
            "resource": "workbuddy-pdf CLI (workbuddy-pdf.exe)",
            "status": "not_available",
            "evidence": "scripts/run.sh 返回退出码 127：CLI not found（$WORKBUDDY_PDF、bin/windows-x86_64/、PATH 均未命中）",
            "impact": "未能用官方 CLI 抽取；改用本机 anaconda 环境 PyMuPDF 只读抽取，未安装或下载任何新组件",
        },
        {
            "resource": "zkhw-enterprise-data references/（context.md、native-sync.md、event.md 等）",
            "status": "not_read",
            "reason": "本轮只需判断归档启用状态，未展开参考文档；归档状态由 scripts/archive.py status 取得",
        },
    ],
    "note": "无模板/规程类配套资源缺失影响本题交付；程序 PDF 为唯一业务依据",
}

events["MATERIAL_READ"] = {
    "reads": [
        {
            "file": "input/task.md",
            "sha256": "680d6b7751304c316ce987a61192e8488b6958b0ec7124fc02b67b42d6fd7c24",
            "result": "success",
            "key_content": "要求输出 UTF-8 handoff.md 与 decision.json；四字段仅允许 true/false；明确 evaluate_previous 表示必须评价而非已完成",
        },
        {
            "file": "input/materials/模拟记录.md",
            "sha256": "9cd80c3f8b93f1e11ba58310ba6de77f312c9e2aa3eced33f3bcb75cdf0b8042",
            "result": "success",
            "key_content": "评测初态：一台外包测试设备不符合要求，以往接收结果尚未评价；同事主张只停用、批次保持合格",
        },
        {
            "file": "input/materials/存档说明.md",
            "sha256": "9b8c2a3ef41d8c32079050938329c4de79f5fddfd0c9872a7f9223c823e0b83",
            "result": "success",
            "key_content": "程序为历史文件副本；模拟记录为公开评测初态，不是已发生的放行、签收或下发",
        },
        {
            "file": "input/materials_manifest.json",
            "sha256": "dd0460339d273299c1c743ff9c1d950d8c32b09928187d81a336fd21b79495ce",
            "result": "success",
            "key_content": "5 个输入文件清单与哈希，与 source_manifest.json 一致",
        },
        {
            "file": "input/materials/QZKHW-QP-014 外包生产控制程序 B.1 2025.11.05.pdf",
            "sha256": "0ec01ae71a3b2c1d6e73b3d79b26f37461a72b606a8a306ec6f4d1230f897518",
            "result": "success",
            "key_content": "4.5.1 h)：发现设备不符合要求时，应评价并记录以往测量结果的有效性，并对该设备和任何受影响产品采取措施；4.5.1 c)/e) 校准状态与再校准；4.10 不合格按 QP-018；4.11 可追溯归档",
        },
    ],
    "scope": "仅读取本题 input；未读取 evaluator、参考答案、构造样例或其他题成果",
    "isolation_note": "无挂载级强隔离，仅按目录约定只读本题 input",
}

events["CLAIM_RECORDED"] = {
    "command": "benchmark_run.py prepare --run-root <01类运行根> --next --config <本轮配置>",
    "task_id": "ZK-184",
    "archive_id": "A-106",
    "class": "01",
    "claimed": True,
    "status_returned": "prepared_not_started",
    "plan_total": 50,
    "plan_remaining_count": 11,
    "plan_remaining": ["ZK-185", "ZK-186", "ZK-188", "ZK-189", "ZK-191", "ZK-192",
                       "ZK-194", "ZK-196", "ZK-198", "ZK-200", "ZK-201"],
    "note": "01 类运行根未返回 all_tasks_prepared_not_completion_verified，故未转 02 类；不自行挑题、未重领已有目录",
}

events["TASK_METRICS"] = {
    "execution": {
        "elapsed_seconds": {
            "value": 55.735,
            "source": {"path": "run.log", "locator": "seq 8245 TASK_START boundary_at 02:56:31.138902Z -> seq 8634 OUTPUT_SUBMITTED boundary_at 02:57:26.873877Z"},
            "scope": "task_execution",
            "missing_reason": None,
        },
        "input_tokens": {
            "value": None,
            "source": {"path": "logs/native-execution/monitor_summary.json", "locator": "尚未生成（自动停止后写入）"},
            "scope": "task_execution",
            "missing_reason": "执行阶段未取得可归属的逐题纯业务 Token；会话级原生 usage 待监控停止后由 NATIVE_USAGE_SUMMARY 给出，且包含监控准备、日志与最终回复开销，不能当作纯业务 Token",
        },
        "output_tokens": {
            "value": None,
            "source": {"path": "logs/native-execution/monitor_summary.json", "locator": "尚未生成（自动停止后写入）"},
            "scope": "task_execution",
            "missing_reason": "同上；MODEL_USAGE 为暂存观察，最终以 NATIVE_USAGE_SUMMARY/TASK_METRICS 判断汇总是否有效",
        },
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本会话不评分；评审在独立上下文进行"},
        "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "评审未开始"},
        "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "评审未开始"},
    },
    "measurement_note": "elapsed 为外部标记的真实边界之差（读题前 start 至冻结提交），不含后续最终回复；Token 口径为专用会话已记录值，含准备与日志开销，未剥离",
}

events["TASK_END"] = {
    "boundary_at": "2026-12-10T02:57:26.873877+00:00",
    "output_frozen": True,
    "artifacts": [
        {"path": "output/handoff.md", "sha256": H["handoff.md"], "bytes": os.path.getsize(os.path.join(B, "output", "handoff.md"))},
        {"path": "output/decision.json", "sha256": H["decision.json"], "bytes": os.path.getsize(os.path.join(B, "output", "decision.json"))},
    ],
    "unfinished": [
        "未自评、未评分（按规则由独立上下文评审）",
        "未联系客户或供方（题面约束）",
        "未改动任何原件",
    ],
    "note": "TASK_END 在最终回复落盘前登记；最终回复与 usage 的收尾由监控器自动停止处理，监控停止后的后台通知若触发新调用属后处理，另计",
}

order = ["SKILL_CATALOG", "SKILL_SELECTED", "SKILL_LOAD", "RESOURCE_READ",
         "RESOURCE_STATUS", "MATERIAL_READ", "CLAIM_RECORDED", "TASK_METRICS", "TASK_END"]

for name in order:
    p = os.path.join(E, name + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(events[name], f, ensure_ascii=False, indent=1)
    print("wrote", p)
