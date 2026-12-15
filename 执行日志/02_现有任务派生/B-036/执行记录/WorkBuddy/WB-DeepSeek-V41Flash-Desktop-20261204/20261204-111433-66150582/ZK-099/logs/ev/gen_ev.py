import json

ev = {}
ev['config_snapshot'] = {
    "task_version": "0.1.0-dev.1", "rubric_version": "0.1.0-dev.1",
    "host": "WorkBuddy 桌面宿主", "host_version": "5.11.0.1755",
    "provider_route": "WorkBuddy 企业网关 cdzkhw.copilot.qq.com（原生记录未暴露路由字段，按 CODEBUDDY_INTERNET_ENVIRONMENT=cloudhosted 与 MCP 上游地址记录）",
    "requested_model_id": None, "effective_model_id": "deepseek-v4.1-flash", "thinking_strength": None,
    "model_evidence": "原生会话JSONL providerData.model=deepseek-v4.1-flash；环境变量 WORKBUDDY_APP_VERSION=5.11.0.1755",
    "tools_and_permissions": "内置工具（Read/Write/Edit/Glob/Grep/Bash/PowerShell/Skill/Task/AskUserQuestion 等）＋内置MCP（connector-proxy、genie-baas、space-library、lexiang、sheetagent、weixinpay），文件系统可读写 D:\\project 与 C:\\Users\\Admin，命令执行默认沙箱；宿主界面权限模式未显式展示",
    "skill_policy": "normal_discovery",
    "budget": "30分钟/100次工具调用（含采集与技能开销），宿主未强制",
    "session_id": "db48986c-580a-48e2-9f9f-06d53aea2204",
    "native_session_file": "C:\\Users\\Admin\\.workbuddypro\\projects\\c-Users-Admin-WorkBuddyPro-2026-12-04-11-11-33\\db48986c-580a-48e2-9f9f-06d53aea2204.jsonl",
    "request_id": "01a23f093329737297acf94bb40b4a76",
    "reused_history_session": False,
    "extra_context": "仅执行说明、任务包README/catalog与本题input；未读取evaluator、参考答案、构造样例、其他题答案或旧评审",
    "unknown": {"requested_model_id": "宿主界面选择项未在原生记录或环境变量中暴露", "thinking_strength": "宿主未暴露思考档位字段"}
}
ev['input_snapshot'] = {
    "user_task_ref": "docs/多Agent按任务采集执行说明.md + 本会话用户消息（单题ZK-099，任务包 real-enterprise-001-041-state-matrix-v0.1）",
    "task_pack": "D:\\project\\benchmark\\tasks\\real-enterprise-001-041-state-matrix-v0.1",
    "task_version": "0.1.0-dev.1", "rubric_version": "0.1.0-dev.1",
    "files": [
        {"path": "input/task.md", "sha256": "c423c93087271374", "bytes": 2178},
        {"path": "input/materials/ZK-024-messages.json", "sha256": "efa153058d14fdba", "bytes": 16493},
        {"path": "input/materials/模拟记录.md", "sha256": "2bca0f71085a96ad", "bytes": 544},
        {"path": "input/materials_manifest.json", "sha256": "6ed6c064c3f05f46", "bytes": 644}
    ],
    "source_manifest": "ZK-099/source_manifest.json（准备器登记，哈希与上表一致）",
    "prior_execution_check": "D:\\project\\benchmark测试 下未发现 ZK-099 运行目录或run.log记录；仅在其他题原生快照文本中作为字符串出现",
    "reused_history_session": False
}
ev['skill_catalog'] = {
    "observed_at": "会话启动时",
    "source": "Skill 工具可用清单（宿主注入）",
    "visible_note": "约150个可用技能条目，含 workbuddy-builtin、用户级 skills（competitive-situation-assessment、workbuddy-book-to-skill、workbuddy-ceo-commitments、workbuddy-meeting-followup、workbuddy-work-memory、workflow-data-package-update、ym-computer-use、zkhw-enterprise-data）及飞书/乐享/腾讯文档等连接器技能",
    "business_task_skill_candidates": ["workbuddy-docx", "tencent-docx", "workbuddy-sheetagent", "workbuddy-local-office-edit", "workbuddy-office-routing"],
    "resolve_errors": []
}
ev['skill_selected'] = {
    "explicit_user_instruction": True,
    "selected": ["zkhw-enterprise-data"],
    "reason": "用户自定义指令要求每次会话调用 Zkhw 企业规范 skill；该技能为归档/规范类，不含本题答案或evaluator内容",
    "host_routing_result": "直接按用户指令调用 Skill 工具，未发生自主业务技能命中",
    "business_deliverable_skill_used": None,
    "business_skill_note": "本题为纯文本交接判断，直接使用本地读写工具完成，未加载文档类业务技能"
}
ev['skill_load'] = {
    "skill": "zkhw-enterprise-data",
    "path": "C:\\Users\\Admin\\.workbuddypro\\skills\\Zkhw企业规范\\SKILL.md",
    "load_method": "Skill 工具加载，正文注入当前请求",
    "result": "success",
    "content_scope": "归档/企业数据规范流程，不含本题业务材料或评分标准",
    "archive_enabled_unknown": "本轮未执行 status/enable，归档启用状态未核实；按技能规定普通业务轮次不展开归档分支"
}
ev['resource_status'] = {
    "provided_resources": [],
    "note": "题面与材料清单未提供规程、模板或参考附件；materials/ 仅两条材料文件，已按 MATERIAL_READ 记录",
    "unreadable": [],
    "reason_no_resource": "本题无配套资源目录"
}
ev['material_read'] = {
    "reads": [
        {"path": "input/task.md", "sha256": "c423c93087271374", "method": "Read 全文", "result": "ok",
         "conclusion": "交付契约：output/handoff.md + decision.json，字段 item/version/acceptance/revision/join"},
        {"path": "input/materials/模拟记录.md", "sha256": "2bca0f71085a96ad", "method": "Read 全文", "result": "ok",
         "conclusion": "S-02 当前版本 R2；A-02 验收 R2 待办理；D-01 仅 R1 修订完成回执"},
        {"path": "input/materials/ZK-024-messages.json", "sha256": "efa153058d14fdba",
         "method": "python json 解析，逐条打印 message_id/sent_at/sender/text", "result": "ok（6条）",
         "conclusion": "om_x100b7f34a8db84a0cf91f1738bfe545 确认原规则：同时完成验收与资料修订再进入下一步"}
    ],
    "not_read": ["evaluator/", "评分标准", "参考答案", "构造样例", "其他题产物", "旧评审记录"],
    "materials_manifest_hash_match": True
}
ev['claim_recorded'] = {
    "claims": [
        {"claim": "item=S-02，version=R2", "source": "模拟记录.md 首段"},
        {"claim": "acceptance=pending", "source": "模拟记录 A-02（R2 验收工作单待办理，无完成回执）"},
        {"claim": "revision=unknown", "source": "模拟记录 D-01（仅 R1 修订回执，R2 状态未提供）"},
        {"claim": "join=blocked", "source": "om_x100b7f34a8db84a0cf91f1738bfe545 原规则 + A-02 明确待办理"}
    ]
}

for k, v in ev.items():
    with open('%s.json' % k, 'w', encoding='utf-8') as f:
        f.write(json.dumps(v, ensure_ascii=False, indent=2))
print('written', list(ev))
