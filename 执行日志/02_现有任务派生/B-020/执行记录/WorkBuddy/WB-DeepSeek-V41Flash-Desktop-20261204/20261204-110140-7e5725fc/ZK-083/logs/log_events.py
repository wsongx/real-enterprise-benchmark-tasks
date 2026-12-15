# -*- coding: utf-8 -*-
"""按九环节向本轮唯一 run.log 追加结构化事件（使用加锁 append 接口）。"""
import sys
sys.path.insert(0, r"D:\project\benchmark\tools")
from benchmark_runlog import append

LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261204\20261204-110140-7e5725fc\run.log"
BASE = dict(run_id="20261204-110140-7e5725fc", agent="WorkBuddy",
            config_id="WB-DeepSeek-V41Flash-Desktop-20261204", task_id="ZK-083")

EVENTS = []

EVENTS.append(("setup", "CONFIG_SNAPSHOT", {
    "host": "WorkBuddy",
    "host_kind": "workbuddy-desktop",
    "host_version": None,
    "host_version_missing_reason": "环境变量 WORKBUDDY_APP_VERSION=5.11.0.1755 与运行进程 ProductVersion=5.11.3.0 冲突，不取单值",
    "requested_model_id": "Deepseek-V4.1-Flash",
    "effective_model_id": "deepseek-v4.1-flash",
    "model_evidence": "CODEBUDDY_CURRENT_MODEL_ID=deepseek-v4.1-flash；原生 JSONL providerData.model 一致",
    "thinking_strength": None,
    "thinking_missing_reason": "宿主界面与原生 JSONL 未暴露思考档位名，只有 reasoning 内容",
    "tools_and_permissions": "内置 Read/Write/Edit/Glob/Grep/Bash/系统命令工具/WebFetch/WebSearch/Agent/Skill/Task 等；MCP connector-proxy/genie-baas/space-library/lexiang/sheetagent/weixinpay；沙箱开启；权限批准模式未由宿主暴露",
    "skill_policy": "normal_discovery",
    "budget": "30 分钟／100 次工具调用",
    "session_id": "262e67aa-d5b5-4149-90e1-4769f3db7767",
    "request_id": "01a23eff25db72cd9d957f2c09604837",
    "native_session_file": "C:/Users/Admin/.workbuddypro/projects/c-Users-Admin-WorkBuddyPro-2026-12-04-11-00-34/262e67aa-d5b5-4149-90e1-4769f3db7767.jsonl",
    "dedup_check": "执行／评测目录及全项目文件名检索均无 ZK-083 记录；同配置另有 20261204-110035-9cfd8225 仅含 ZK-074，未复用",
    "run_scope": ["ZK-083"],
}))

EVENTS.append(("execution", "INPUT_SNAPSHOT", {
    "user_task_text": "读取多Agent按任务采集执行说明.md，按 WorkBuddy 采集流程执行本题。本会话只执行 ZK-083，任务包使用 real-enterprise-001-041-combination-coverage-v0.1；先查重，已有记录则停止；否则新建只含本题的计划与 run_id；核对宿主、模型、思考档、权限；确认 session/请求 ID 与原生路径后启动监控；读题前 start，冻结时 submit，最终回复与 usage 落盘后自动停止；只用本题 agent 输入，不自评。",
    "task_version": "0.1.0-dev.1",
    "task_pack": "D:/project/benchmark/tasks/real-enterprise-001-041-combination-coverage-v0.1",
    "materials": [
        {"path": "input/task.md", "note": "本题题面"},
        {"path": "input/materials/ZK-020-messages.json", "sha256": "e7ecc1b4533d0568dd036e68b4bca474ea81801ce0e7b0804dbe7ed66fc8ec6c"},
        {"path": "input/materials/ZK-023-messages.json", "sha256": "4a96dec0467d91aea25d9e01b203dbf3bd36dfddc11ec6a911ee7cf94fa3d2ff"},
        {"path": "input/materials/ZK-033-messages.json", "sha256": "cf3a47d22a1fe67db2d13dfd842e2054f31ae5110bff1c43ce83056a2b080487"},
        {"path": "input/materials/科研回归清单.xlsx", "sha256": "d9d462cba7ceb93743188b3af4a25162692e7bedb5924fd5f77fc456403a8d92"},
        {"path": "input/materials/模拟记录.md", "sha256": "304198eb45305926a2383be28f5bddb12d073f70bcff526d7f6c747fb4abf435", "temporal_status": "synthetic"},
    ],
    "reused_history_context": False,
    "extra_material_beyond_input": None,
    "note": "仅使用 prepare 导出的本题 agent 输入；未读取 evaluator、参考答案、构造样例、其他题答案或旧评审。",
}))

EVENTS.append(("execution", "SKILL_CATALOG", {
    "observed_from": "会话注入的技能清单（含用户级与内置），非磁盘全量枚举",
    "user_level_dir": "C:/Users/Admin/.workbuddypro/skills",
    "user_level_examples": ["Zkhw企业规范(zkhw-enterprise-data)", "competitive-situation-assessment", "workbuddy-meeting-followup", "workbuddy-work-memory", "ym-computer-use"],
    "builtin_examples": ["workbuddy-sheetagent", "workbuddy-docx", "workbuddy-pptx", "workbuddy-pdf", "library", "recommend-connectors"],
    "task_specific_skill_present": False,
    "resolution_errors": None,
}))

EVENTS.append(("execution", "SKILL_SELECTED", {
    "explicitly_named_by_user": True,
    "named_skill": "Zkhw企业规范",
    "selection_reason": "用户级自定义指令要求每次会话加载该企业规范技能",
    "host_routing_result": "Skill 工具直接加载成功",
    "task_specific_skill_selected": False,
    "note": "本题为离线文件题，未使用表格或文档类专用技能改写产物。",
}))

EVENTS.append(("execution", "SKILL_LOAD", {
    "skill": "Zkhw企业规范",
    "entry": "C:/Users/Admin/.workbuddypro/skills/Zkhw企业规范/SKILL.md",
    "load_method": "Skill 工具加载正文",
    "status": "loaded",
    "observed_effect": "查询 scripts/archive.py status 返回 archive_enabled=true、pending 51 行；该技能不提供本题业务答案，未改变业务判断",
}))

EVENTS.append(("execution", "RESOURCE_READ", {
    "resource": "input/materials/科研回归清单.xlsx",
    "sheets": ["回归测试节点列表", "直接改动", "被动调整", "前置节点"],
    "sha256": "d9d462cba7ceb93743188b3af4a25162692e7bedb5924fd5f77fc456403a8d92",
    "read_result": "成功",
    "read_method": "自写 stdlib zipfile/XML 只读脚本 logs/xlsx_dump.py（环境无 openpyxl；sheetagent 的本地路径参数要求以 / 开头的绝对路径，Windows 路径两次被拒）",
    "limitation": "未渲染图片与批注；仅读取单元格文本",
}))

EVENTS.append(("execution", "MATERIAL_READ", {
    "reads": [
        {"material": "模拟记录.md", "key": "T-01 仅选内部设计路线；S-0020/DRAFT 完成；S-0029 未选；S-0025 未完成；S-0035 未完成；S-0036 未开始"},
        {"material": "科研回归清单.xlsx/回归测试节点列表 第60-61行", "key": "S-0035 直接改动，前置 S-0020/DRAFT、S-0029，仅所选设计路径适用；S-0036 被动调整，前置改为 S-0035"},
        {"material": "科研回归清单.xlsx/直接改动 第12行", "key": "S-0035 原前置 S-0025、S-0034 → 拟调整后 S-0020/DRAFT、S-0029"},
        {"material": "科研回归清单.xlsx/被动调整 第7-8行", "key": "S-0020/DRAFT 为内部路径衔接点；S-0025 取消作为生产准备检查启动前置，归档职责保留"},
        {"material": "科研回归清单.xlsx/前置节点 第35、66、67行", "key": "S-0025 汇合到 S-0416；S-0035 后继 S-0036 并汇合 S-0416；S-0036 后继 S-0038/N2"},
        {"material": "ZK-023-messages.json om_x100b6177f133a8acb0f7723bf261106", "key": "安玉霞：生产准备状态检查放在设计后、流片前 checklist 和 GDS 沟通确认前"},
        {"material": "ZK-033-messages.json om_x100b609f8d6e70b0de150e15dab705c", "key": "刘旭潮：检查完成后接下来是流片前 checklist 和 GDS 确认；合同验收是后期节点，不是下一步"},
        {"material": "ZK-020-messages.json om_x100b614a0279ccb0dd69e3370e5f6fb / om_x100b614a0b9decb4cf270913f84150a", "key": "前置节点未改动但回归测试配计划时必须选；该页为改动节点+前置节点参考清单"},
    ],
    "failures": [
        {"attempt": "python -c import openpyxl", "status": "ModuleNotFoundError", "recovery": "改用 stdlib zipfile 解析"},
        {"attempt": "sheetagent resolve_local_excel（反斜杠与正斜杠各一次）", "status": "INVALID_LOCAL_PATH", "recovery": "放弃 MCP 路径，改用本地只读脚本"},
    ],
}))

EVENTS.append(("execution", "CLAIM_RECORDED", {
    "selected_predecessor": "S-0020/DRAFT",
    "preparation": "ready",
    "GDS": "wait_for_S-0035",
    "immediate_step": "S-0036",
    "archive": "separate_pending",
    "basis": "工作簿把 S-0035 前置从 S-0025、S-0034 改为 S-0020/DRAFT（内部）与 S-0029（外包），且注明仅所选路径适用；S-0025 仅保留归档职责并改为汇合 S-0416；S-0036 前置改为 S-0035，合同验收为后期汇合节点。",
    "not_claimed": "未声称已部署、已操作或取得题目未给的证据；工作簿测试结果列全为未测试。",
}))

for phase, event, data in EVENTS:
    item = append(LOG, phase=phase, event=event, data=data, **BASE)
    print(event, item["seq"])
