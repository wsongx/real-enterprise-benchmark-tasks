import json, os
d = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-110145-f25a18d7\ZK-085\logs\logdata"

events = {}

events["03-skill-catalog.json"] = {
  "visible_catalog_source": "宿主注入的 <available_skills> 目录（会话可见清单，非磁盘全量）",
  "user_level_dir": "C:\\Users\\Admin\\.workbuddypro\\skills",
  "user_level_count": 8,
  "user_level_names": ["competitive-situation-assessment","workbuddy-book-to-skill","workbuddy-ceo-commitments","workbuddy-meeting-followup","workbuddy-work-memory","workflow-data-package-update","ym-computer-use","zkhw-enterprise-data"],
  "builtin_dir": "workbuddy-builtin",
  "builtin_count": 29,
  "plugin_cache_groups": ["find-skills(1)","飞书 lark-* 系列(约28)","乐享 lexiang-knowledge-base(1)"],
  "parse_errors": None,
  "note": "目录可见性为宿主注入结果；本次未枚举磁盘文件哈希，未核各技能包版本哈希"
}

events["04-skill-selected.json"] = {
  "explicit_user_specified": "zkhw-enterprise-data（用户长期自定义指令要求每次会话调用；属归档规范，非本题业务技能）",
  "task_business_skill_selected": None,
  "host_routing_result": "本题未触发业务技能路由；题面为静态材料判断与文档交付，直接使用 Read/Bash 与本地文件工具",
  "candidate_skills_not_used": ["workbuddy-docx","tencent-docx","workbuddy-sheetagent"],
  "reason_not_used": "交付契约为 output/ 下 UTF-8 handoff.md 与 decision.json，直接写文件即可，不需要 Office 或表格技能"
}

events["05-skill-load.json"] = {
  "skill": "zkhw-enterprise-data",
  "load_method": "Skill 工具加载",
  "entry_path": "C:\\Users\\Admin\\.workbuddypro\\skills\\Zkhw企业规范",
  "loaded_at_phase": "会话开始、读题前",
  "content_entered_request": True,
  "purpose": "企业归档规范；按 skill 说明，普通业务回复只交付业务结果，归档未启用时跳过归档分支",
  "task_business_impact": "无：未改变本题材料、判断或交付格式"
}

events["06-resource-status.json"] = {
  "resource_status": "no_task_specific_resource",
  "missing_reason": "本题未提供模板、规程或参考文件；input 仅含 task.md、materials_manifest.json 与 materials/ 三个文件",
  "sop_file_note": "ZK-008 消息 om_x100b62ab75f420b0ce39afb3ad50f21 引用的《集成电路-科研 SOP确认 2026.10.22.xls》未在本题 materials 中提供，仅有消息正文与引用；按题面规定，未提供的附件不作为评分依据"
}

events["07-material-read-task.json"] = {
  "path": "input/task.md",
  "sha256": "72cfab37f6239e6613335f979d2dce65f1259d3779b8eb30f0ca4dd61e465232",
  "bytes": 2152,
  "read_tool": "Read",
  "read_result": "ok",
  "key_requirements": ["按两个项目分别判断 SOP、配置复制、岗位映射范围","区分全局映射声明与已有任务是否重新派发的证据","不把科研套用生产通知单审批","交付 handoff.md 与 decision.json（4 个枚举字段）"]
}

events["08-material-read-sim.json"] = {
  "path": "input/materials/模拟记录.md",
  "sha256": "f6efdc14367f571157edb32c4d130decba217d908ec743cfa75173e920044c95",
  "bytes": 481,
  "read_tool": "Read",
  "read_result": "ok",
  "key_content": ["X0 的 ATE SOP 绑定 V1","发布 V2 后新建 X1，并从 X0 复制人员和阶段配置","模拟版本记录：X1 绑定 V2，X0 仍绑定 V1","岗位映射调整声明为全局生效","两项目没有提供节点重派、审批完成或实际业务执行回执","两组真实讨论适用于此模拟事项，但不是同一历史实例"]
}

events["09-material-read-zk008.json"] = {
  "path": "input/materials/ZK-008-messages.json",
  "sha256": "e095c1264ba4df531bcb634bc9d0bbcad62466df80812fad3f00cb5ff9cfae34",
  "bytes": 33007,
  "read_tool": "Read",
  "read_result": "ok",
  "message_count": 17,
  "key_message_ids": ["om_x100b61369a8904a4b01c5bb73735ac5","om_x100b6135a88828bcb4bd1a49fa53c80","om_x100b6135b645c908de6090f655b85e4","om_x100b6136583314a8ce521f79977f733","om_x100b6135b3d7f0b8ce85746472e2a6b"]
}

events["10-material-read-zk036.json"] = {
  "path": "input/materials/ZK-036-messages.json",
  "sha256": "bada97ec3820dd8188a259d8d0affa93665e9186b06723835294d91c6cf14418",
  "bytes": 55432,
  "read_tool": "Bash + python json 解析（逐条输出 message_id/position/msg_type/sender/sent_at/text）",
  "read_result": "ok",
  "message_count": 37,
  "key_message_ids": ["om_x100b6063f0c800a0ce1333246f33340","om_x100b6063879af848b0e4eff32160174","om_x100b6052c567a48cb097f46c6b6c1f5","om_x100b60537ae1ac98cd07b7b023d0d09","om_x100b60ce10cb94b4c48ebbf0b8d5dd3","om_x100b60ce110c10b8b0e350a75595510","om_x100b60ce2b5dec54b09679d2e07bbd1","om_x100b60ce26782084b07d2c677b5e913","om_x100b7f0ea50b94b0dfd34aed71a2b55"]
}

events["11-claims.json"] = {
  "claims": [
    {"claim_id": "K1", "claim": "X0 仍绑定 ATE SOP V1，不因 V2 发布自动升级", "source_refs": [{"path":"materials/模拟记录.md","locator":"第3行"},{"path":"materials/ZK-008-messages.json","locator":"om_x100b61369a8904a4b01c5bb73735ac5（pos 398）第1条『新建项目生效』"}]},
    {"claim_id": "K2", "claim": "X1 为 V2 发布后新建，绑定 V2", "source_refs": [{"path":"materials/模拟记录.md","locator":"第3行"},{"path":"materials/ZK-008-messages.json","locator":"om_x100b61369a8904a4b01c5bb73735ac5 第1条"}]},
    {"claim_id": "K3", "claim": "岗位映射调整声明为全局生效，但无证据表明 X0 已有在途任务节点被重新派发", "source_refs": [{"path":"materials/ZK-008-messages.json","locator":"om_x100b61369a8904a4b01c5bb73735ac5 第2条『修改了测试负责人的岗位映射关系（全局生效）』"},{"path":"materials/模拟记录.md","locator":"第3行『没有提供节点重派、审批完成或实际业务执行回执』"}]},
    {"claim_id": "K4", "claim": "复制内容性质为配置（人员、阶段/计划骨架），不含完成状态与审批结果", "source_refs": [{"path":"materials/ZK-036-messages.json","locator":"om_x100b60ce26782084b07d2c677b5e913『复制某一个项目的全套配置，然后根据项目具体情况调整』"},{"path":"materials/ZK-036-messages.json","locator":"om_x100b60537ae1ac98cd07b7b023d0d09『复制完，整个项目的配置（人员、阶段等）不需要再重新选择，自动带出来』"}]},
    {"claim_id": "K5", "claim": "科研复制场景不套用生产通知单审批", "source_refs": [{"path":"materials/ZK-036-messages.json","locator":"om_x100b60ce110c10b8b0e350a75595510『我这边复制的都是科研的，生产的没有』"},{"path":"materials/ZK-036-messages.json","locator":"om_x100b60ce2b5dec54b09679d2e07bbd1『科研就不涉及您说的生产通知单的事情』"}]},
    {"claim_id": "K6", "claim": "历史反馈显示复制功能曾不可用（前置流程进度为空、恢复前置流程需自配），后续称已优化，但无本次模拟的功能回执", "source_refs": [{"path":"materials/ZK-036-messages.json","locator":"om_x100b6052c567a48cb097f46c6b6c1f5（pos 1498）"},{"path":"materials/ZK-036-messages.json","locator":"om_x100b7f0ea50b94b0dfd34aed71a2b55（pos 1717）"}]}
  ]
}

for name, data in events.items():
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("wrote", name)
