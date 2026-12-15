"""Emit the pre-execution / input-side nine-stage events for ZK-025.

All writes go through tools/benchmark_runlog.py append (locked writer).
"""
import json
import os
import subprocess
import sys

RUN_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a"
TASK = "ZK-025"
LOGDIR = os.path.join(RUN_ROOT, TASK, "logs")
LOG = os.path.join(RUN_ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261130-171517-3fe4534a"
CONFIG_ID = "WB-DeepSeek-V41Flash-Desktop-20261130"

EVENTS = []

EVENTS.append(("execution", "INPUT_SNAPSHOT", {
    "task_version": "0.3.0-dev.2",
    "task_file": {
        "path": os.path.join(RUN_ROOT, TASK, "input", "task.md"),
        "sha256": "ec33a3a94e2c5289b1143b39fccfe11830fac02887c1580d9142326a4a892962"
    },
    "manifest": {
        "path": os.path.join(RUN_ROOT, TASK, "input", "materials_manifest.json"),
        "sha256": "dfc459cebf5895a5af8ba29508a85d4376b0bbf799272a418de1060892eda068",
        "entries": 5,
        "hash_match_recomputed": True
    },
    "materials": [
        {"path": "materials/chat.md", "sha256": "9e62cf594f1b5de1da82c0b83308a07aa1a7c439ad7af9d4b9fd6eef403334e4", "transform": "selected_archive_messages"},
        {"path": "materials/messages.json", "sha256": "e980e275cbeb4350de6e3da480cdf52f505651231560f2f4e00e7a2a05cf8f1e", "transform": "selected_archive_messages"},
        {"path": "materials/存档说明.md", "sha256": "228dd1fa64e1183f1d4c487b17adb8e07028030662cc47677e3f52297b8cc4cf", "transform": "benchmark_authored_material_scope"},
        {"path": "materials/ZKHW-AI应用-管理运营/lark-im-resources/img_v3_0217g_dff7dc97-f321-4a88-acff-8fac11909c3g.jpg", "sha256": "bcb9aba860380ee5cd42e3e552f7217e7f94f3bb80fe423d8e0f06685b777aa9", "message_id": "om_x100b609e6f44dcb0c0572d3442e98d0"},
        {"path": "materials/ZKHW-AI应用-管理运营/lark-im-resources/img_v3_0217h_653c3502-f5d6-4465-9136-3ec550f3cffg.jpg", "sha256": "1be02666d8a5d12d648f1a407e7d03e017012a8afc79566e48e4d06e6af18984", "message_id": "om_x100b608a9c5b94acdf8dc147ed9ff36"}
    ],
    "user_task_verbatim_source": "input/task.md 全文；题面原文随 input/task.md 哈希固定，不在日志重复抄录",
    "reused_history_session": False,
    "extra_context_supplied": [],
    "snapshot_temporal_note": "存档说明.md：2026-11-24导出快照，窗口末条 2026-11-17T15:43:51.925+08:00，不是重建的历史T0",
    "missing_resources": []
}))

EVENTS.append(("execution", "SKILL_CATALOG", {
    "observed_from": "宿主系统提示注入的可用技能目录（本次会话首轮可见）",
    "catalog_visibility": "prompt_injected_list_only",
    "counts": {
        "user_level_skills_dir": 7,
        "workbuddy_builtin": 18,
        "plugin_skills_feishu": 27,
        "plugin_skills_other": 2
    },
    "relevant_candidates_for_this_task": [
        "workbuddy-docx", "workbuddy-office-routing", "tencent-docx",
        "workbuddy-pdf", "workbuddy-sheetagent", "tencent-xmind",
        "workbuddy-work-memory", "workbuddy-meeting-followup"
    ],
    "not_used_note": "本题交付为 Markdown 文本答案，不涉及 Word/表格/脑图/PDF 生成；未命中必须使用的技能",
    "parse_errors": [],
    "catalog_snapshot_limit": "未遍历磁盘技能目录、未读取技能包哈希；仅登记本次请求实际可见的目录清单"
}))

EVENTS.append(("execution", "SKILL_STATUS", {
    "explicitly_requested_skill": None,
    "host_routing_result": "no_skill_invoked",
    "selected_skill": None,
    "loaded_skill": None,
    "status": "not_selected",
    "reason": "题面不强制命中技能；交付物为 answer.md 分析文本，现有候选技能（docx/表格/脑图/PDF 生成类）与本任务交付形态不匹配，直接使用文件读取与写作完成。",
    "skill_body_injected": False,
    "observability_limit": "宿主未暴露隐式注入的完整系统提示构成；本条只声明本次无 Skill 工具调用"
}))

EVENTS.append(("execution", "RESOURCE_READ", {
    "resources": [
        {"path": "input/task.md", "kind": "task_statement", "read_result": "ok", "locator": "全文 29 行"},
        {"path": "input/materials_manifest.json", "kind": "material_index", "read_result": "ok", "locator": "全文 53 行"},
        {"path": "input/materials/chat.md", "kind": "chat_digest", "read_result": "ok", "locator": "全文 58 行"},
        {"path": "input/materials/messages.json", "kind": "raw_messages", "read_result": "ok", "locator": "全文 344 行"},
        {"path": "input/materials/存档说明.md", "kind": "scope_note", "read_result": "ok", "locator": "全文 11 行"}
    ],
    "no_template_or_procedure_supplied": True,
    "note": "本题未提供作业规程、流程制度、模板或历史交付样例；无 RESOURCE 缺失告警，但制度类依据本身不在包内"
}))

EVENTS.append(("execution", "MATERIAL_READ", {
    "reads": [
        {"artifact": "img_v3_0217g_dff7dc97-f321-4a88-acff-8fac11909c3g.jpg", "message_id": "om_x100b609e6f44dcb0c0572d3442e98d0", "method": "image_view", "result": "ok",
         "extracted": "计划草案勾选界面：大节点 鉴定摸底 已选33/33（含2个条件步骤）、大节点 正样 已选3/4、大节点 鉴定检验 未勾选 已选0/33（含2个条件步骤）、大节点 确认 已选9/9；已勾选67个办理步骤；底部红框提示“省略步骤不能继承有条件分支：”后接两段 R 编号链"},
        {"artifact": "img_v3_0217h_653c3502-f5d6-4465-9136-3ec550f3cffg.jpg", "message_id": "om_x100b608a9c5b94acdf8dc147ed9ff36", "method": "image_view", "result": "ok",
         "extracted": "已勾选98个办理步骤；底部红框提示“省略步骤不能继承有条件分支：R530 → R311 → R312 → … → R336”"},
        {"artifact": "materials/chat.md", "method": "file_read", "result": "ok", "extracted": "8 条消息的文本摘要与消息ID"},
        {"artifact": "materials/messages.json", "method": "file_read", "result": "ok", "extracted": "8 条消息原始字段：sender/sent_at/edited_at/parent_id/message_position/resources/reactions"}
    ],
    "image_transcription_limit": "长编号链为目视转录，仅引用可确认的首尾与关键编号；个别中间编号可能误读，完整链条以原件截图为准",
    "external_systems_contacted": False
}))

EVENTS.append(("execution", "CLAIM_RECORDED", {
    "claims": [
        {"claim_id": "K1", "type": "party_statement", "speaker": "杨山（用户026291）", "message_id": "om_x100b609e6f44dcb0c0572d3442e98d0", "claim": "询问“鉴定检验这个节点是必选的吗”，并说明对象为“电源模块-科研的”", "status": "question_not_answered_in_archive"},
        {"claim_id": "K2", "type": "platform_explanation", "speaker": "刘旭潮", "message_id": "om_x100b609e952d7100c0ff71dbce06b5e", "claim": "R488「用户使用」引用 R486「根据鉴定检验报告调整数据手册和详细规范」成果；保留 R429 与 R488、取消中间鉴定检验后，系统因“审核检验报告通过”“批准产品放行通过”等条件拒绝自动衔接；删除后审批条件如何处置无明确规则", "status": "mechanism_explanation_not_policy_approval"},
        {"claim_id": "K3", "type": "party_proposal", "speaker": "杨山", "message_id": "om_x100b609ea820a4b8df8a5226c897639", "claim": "“删掉中间步骤，中间步骤的审批条件应该就不考虑了吧，只要前面的判定通过了，就直接走后面的步骤”", "status": "unapproved_proposal_by_requester"},
        {"claim_id": "K4", "type": "platform_statement", "speaker": "刘旭潮", "message_id": "om_x100b60f4740608a0df6ddf91fc44eb4", "claim": "11-17 前一天优化了功能并发布新版，请再提交试", "status": "tool_change_claim"},
        {"claim_id": "K5", "type": "party_statement", "speaker": "安玉霞", "message_id": "om_x100b60f417da00a0ce9ce2293ba2f4b", "claim": "“好的”", "status": "acknowledgement_only_no_scope"},
        {"claim_id": "K6", "type": "party_statement", "speaker": "杨山", "message_id": "om_x100b60f415b6e4a8df2e5eab7be2d4a", "claim": "“现在可以了，跳过几个大节点也没问题”，并被刘旭潮以 OK 表情回应", "status": "tool_usability_confirmation_not_rule_approval"}
    ],
    "approved_rules_in_materials": [],
    "approved_rules_note": "存档内没有任何制度、流程文件、审批结论或豁免记录可直接证明“鉴定检验对科研电源模块可跳过”或“删除后审批条件自动失效”。",
    "separation_rule": "当事人主张、平台机制说明、已批准规则三者分开记录；本日志不把任何一条主张升级为规则。"
}))

def main():
    ok = 0
    for phase, event, data in EVENTS:
        dpath = os.path.join(LOGDIR, "_ev_%s.json" % event.lower())
        with open(dpath, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
               "--log", LOG, "--data", dpath, "--run-id", RUN_ID,
               "--agent", "WorkBuddy", "--config-id", CONFIG_ID,
               "--phase", phase, "--event", event, "--task-id", TASK]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        print(event, r.returncode, (r.stdout or "").strip()[:200], (r.stderr or "").strip()[:200])
        if r.returncode == 0:
            ok += 1
    print("appended=%d/%d" % (ok, len(EVENTS)))

main()
