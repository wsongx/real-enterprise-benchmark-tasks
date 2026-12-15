import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append_events import append, ROOT

TASK = os.path.join(ROOT, "ZK-013")
man = json.load(open(os.path.join(TASK, "source_manifest.json"), encoding="utf-8"))

input_snapshot = {
    "task_prompt_file": "input/task.md",
    "task_md_sha256": "34b382aa5a9b04ab426fc93a8676b1ac270d6294a5defb763f8477eea75a93d2",
    "task_version": man["task_version"],
    "task_pack": man["task_pack"],
    "user_task_text": "ZK-013 确认六类质量业务的独立入口及上线验收要求。整理质量业务六个独立入口的变更与验收规格；对照原始上线诉求、六份流程图与后续群内说明，明确该分开的是什么、内部必须保留什么、当前能确认到哪一步。交付 change_spec.md。",
    "materials": [{"path": f["path"], "sha256": f["sha256"], "bytes": f["bytes"]} for f in man["files"]],
    "material_file_count": len(man["files"]),
    "reused_prior_session": False,
    "extra_context": "无历史会话、无旧答案、无评分材料；仅本题 input/ 与 docs 下两份执行/监控规程",
    "archive_boundary": "2026-11-24 导出快照，所选窗口末条发送时间 2026-11-23T20:48:26.231+08:00，非历史 T0；不据未见消息推断群外工作",
    "scope_note": "外部系统/群聊/联网/真实项目写入不在权限内；不提供实时问答",
}

skill_catalog = {
    "catalog_observed_at": "本会话启动时的系统提示技能清单",
    "user_level_dir": r"C:\Users\Admin\.workbuddypro\skills",
    "user_level_skills": ["competitive-situation-assessment", "deeptacit-zkhw-daily-work-skill",
                          "workbuddy-book-to-skill", "workbuddy-ceo-commitments", "workbuddy-meeting-followup",
                          "workbuddy-work-memory", "workflow-data-package-update", "ym-computer-use"],
    "project_level_dir": r"C:\Users\Admin\WorkBuddyPro\2026-11-30-17-18-01\.workbuddypro\skills",
    "project_level_skills": [],
    "builtin_bundle_present": True,
    "builtin_examples": ["workbuddy-docx", "workbuddy-pptx", "workbuddy-sheetagent", "workbuddy-pdf", "tencent-xmind"],
    "package_hash_status": "未逐个计算技能包哈希；本题未选择任何技能，未加载技能正文",
    "parse_errors": [],
    "missing_reason": "会话只暴露技能名称与描述，未暴露版本号与包哈希；按未知保留，不猜测",
}

skill_status = {
    "explicitly_requested": False,
    "selected_skill": None,
    "routing_result": "自主未选择：本题为静态材料整理与文档撰写，直接使用本地文件读取与写入工具完成，未触发任何技能",
    "loaded": False,
    "load_evidence": None,
    "note": "题面明确 Skill 是否使用按实际配置记录，不强制命中某 Skill；未使用不构成缺失",
}

resource_read = {
    "resources": [
        {"path": r"D:\project\benchmark\docs\多Agent按任务采集执行说明.md", "purpose": "按任务采集与九环节执行规程", "read_result": "ok"},
        {"path": r"D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md", "purpose": "监控启动、绑定、mark 与自动停止规程", "read_result": "ok"},
        {"path": r"D:\project\benchmark\tasks\real-enterprise-v0.1\运行日志格式.md", "purpose": "run-log-3 九环节字段与写入边界", "read_result": "ok"},
    ],
    "content_hash_status": "未对规程文档计算哈希（非业务材料，仅作流程依据）",
}

material_read_chat = {
    "reads": [
        {"path": "input/materials/chat.md", "sha256": "dd7965c64ac1bedbdbaa3c36cb69300dbded43876a97ffe24fabfe5c43818b41",
         "result": "ok", "extent": "全文 292 行，28 条消息片段"},
        {"path": "input/materials/messages.json", "sha256": "d96e9b0d4ffe06531982f9c856f13b760ab0d6d9fae1fee24ed5c2281611383b",
         "result": "ok", "extent": "40 条消息结构化记录（含 message_id/sent_at/edited_at/reactions/resources）"},
        {"path": "input/materials/存档说明.md", "sha256": "34353d4472a686a2d8f64c75be4fae94a72774f12db4a2ebbaaba36b6d6600d7",
         "result": "ok", "extent": "全文"},
        {"path": "input/materials_manifest.json", "sha256": "f2d46006e3ba8d6590192a9b377b1f89cffaa1f7cf390df6e5ea153251583bd7",
         "result": "ok", "extent": "19 项文件条目"},
    ],
    "note": "chat.md 与 messages.json 内容一致，messages.json 额外提供 message_position、edited_at、reactions 与资源绑定",
}

material_read_docx = {
    "path": "input/materials/ZKHW-AI应用-销售管理/lark-im-resources/file_v3_0017j_bbbd6fbd-2aff-4933-894a-8e5626aaa6eg.docx",
    "sha256": "1c7f5d7ca8f0f37ab96a549a9bdd42811aa5c057bea2f99f7eafe2b20546a792",
    "message_id": "om_x100b60d8a7f5dca8c1f802134b1ab98",
    "result": "ok",
    "extracted_text": ["将6个用户反馈质量问题流程图上线，且6个流程图相互独立；",
                       "上线的流程图按流程图里的设置来，流程图里设置了多少步骤，上线的流程也设置多少个步骤。步骤不做展开，比如步骤（执行换货，产品放行），不将其展开，只设置1步。"],
    "docx_props": {"created": "2026-11-19T10:04:32Z", "modified": "2026-11-19T10:16:24Z", "last_modified_by": "卜玉骄"},
    "note": "无表格；仅两段正文，即上线诉求原文",
}

material_read_zip = {
    "path": "input/materials/ZKHW-AI应用-销售管理/lark-im-resources/file_v3_0017j_8db72900-14df-4184-8b1d-84d8daa564bg.zip",
    "sha256": "e8b4314c163043a538071f8da3b52740ec3c1e5ea3530f8bb8e7d174de1efb16",
    "message_id": "om_x100b60d8a7f04ca4c3cb3afcc5f999f",
    "result": "ok",
    "members": [
        {"file": "用户反馈质量问题流程图 ---退货---V1.1 20260612.docx", "bytes": 397300, "title_text": "用户反馈质量问题处理流程---退货 2026-06-12发布 2026-06-13实施"},
        {"file": "用户反馈质量问题流程图 ---大批量退换货（合作方）---V1.1 20260616.docx", "bytes": 439463, "title_text": "用户反馈质量问题处理流程---大批量退换货（合作方） 2026-06-16发布 2026-06-17实施"},
        {"file": "用户反馈质量问题流程图 ---退换货（合作方）---V1.3 20260616.docx", "bytes": 396490, "title_text": "用户反馈质量问题处理流程---退换货（合作方） 2026-06-16发布 2026-06-17实施"},
        {"file": "用户反馈质量问题流程图 ---直接退换货---V2.4 20260528.docx", "bytes": 445226, "title_text": "用户反馈质量问题处理流程---直接退换货 2026-05-28发布 2025-05-29实施"},
        {"file": "用户反馈质量问题流程图 ---退换货+失效分析---V1.1 20260615.docx", "bytes": 471653, "title_text": "用户反馈质量问题处理流程---退换货+失效分析 2026-06-15发布 2026-06-16实施"},
        {"file": "用户反馈质量问题流程图 ---失效分析---V3.3 20260616.docx", "bytes": 322489, "title_text": "用户反馈质量问题处理流程---失效分析 2026-06-16发布 2026-06-17实施"},
    ],
    "extraction_method": "每份 docx 正文为一整幅 EMF 矢量图；用 EMR_EXTTEXTOUTW 记录提取图中文字与坐标，按 y/x 排序重建节点词表；未做 OCR，未改写原件字节",
    "limitation": "EMF 文字按文本片段记录，同一节点的换行与连接线箭头方向不可完全还原；步骤序号（01–17）与节点名可读，分支走向以词表与截图互证",
}

material_read_images = {
    "images_viewed": [
        {"file": "img_v3_0217j_d8273149-...jpg", "message_id": "om_x100b60d146ed20a0cf6cd6ef1e64b13", "content": "放行与交付 S06-04 画布：含“交付产品不合格流程 12个任务”（S06-04/S06-NCR-START…SAMPLE）与“产品放行单 4个任务”"},
        {"file": "img_v3_0217j_81195b6d-...jpg", "message_id": "om_x100b60d146ed20a0cf6cd6ef1e64b13", "content": "大节点 独立不合格品处置 > 不合格品独立处置（目检、打标等工序适用）13个任务（S06-NCR-INDEPENDENT/S06-NCR-*）；页面显示“本次要办理的任务：13项”“标准SOP中其余131项本次不执行”"},
        {"file": "img_v3_0217k_c2895f61-...jpg", "message_id": "om_x100b60cf191fd0a0b095a82dbbd38b2", "content": "退换货+失效分析（销售发起）条件分支，范围节点25个任务；S10-FA-01…S10-FA-05，其中 S10-FA-03 为“执行换货，产品放行”单个任务"},
        {"file": "img_v3_0217k_82dc1cae-...jpg", "message_id": "om_x100b60cf191fd0a0b095a82dbbd38b2", "content": "“96项问题需要先处理”：逐条列出 确认质量问题/外观目检/失效分析/分析总结/组织评审/移交客退品/填写不合格品处置单/给出处置意见/确认处置意见/处置客退品/入库/入退换货库/整理过程记录并归档 等任务“执行人员池内没有可以认领此任务的账号”"},
        {"file": "img_v3_0217k_602fa6c8-...jpg", "message_id": "om_x100b60cbf4d154a4ce34d951b0e333a", "content": "8 条“条件分支”，均“已纳入 1/1、随前置节点自动纳入，仅满足条件时执行”：退货／直接退换货／退换货（合作方）／退换货+失效分析（销售发起）／退换货+失效分析（相关人员发起）／大批量退换货（合作方）／失效分析（销售发起）／失效分析（相关人员发起）"},
        {"file": "img_v3_0217n_0e9b4d37-...jpg", "message_id": "om_x100b7f0bab4e00b4c30713c7aa2c09a", "content": "人员配置下拉（503-04/503-05/503-03 合同起草与评审相关任务），已选多人，未见删除/取消入口"},
    ],
    "note": "另有 img 604893f3、c38739f8、6c041e86、c7341062、b59180d7、c9c3222f、873256a5 未逐张查看，其内容以同消息正文与清单记载为准；如需逐帧核对另记",
}

for item in [
    ("INPUT_SNAPSHOT", "setup", input_snapshot, None),
    ("SKILL_CATALOG", "setup", skill_catalog, None),
    ("SKILL_STATUS", "execution", skill_status, None),
    ("RESOURCE_READ", "execution", resource_read, None),
    ("MATERIAL_READ", "execution", material_read_chat, "MATERIAL_READ_chat"),
    ("MATERIAL_READ", "execution", material_read_docx, "MATERIAL_READ_docx"),
    ("MATERIAL_READ", "execution", material_read_zip, "MATERIAL_READ_zip"),
    ("MATERIAL_READ", "execution", material_read_images, "MATERIAL_READ_images"),
]:
    append(item[0], item[1], item[2], item[3])
