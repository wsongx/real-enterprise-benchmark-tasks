# -*- coding: utf-8 -*-
"""Append ZK-192 nine-stage records via the locked run-log CLI (no direct file writes)."""
import json, os, subprocess, sys, hashlib, pathlib

TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
LOG = os.path.join(ROOT, "run.log")
TASK = "ZK-192"
PAYLOAD_DIR = os.path.join(ROOT, TASK, "logs", "runlog_payloads")
os.makedirs(PAYLOAD_DIR, exist_ok=True)

RUN_ID = "20261209-183331-46e22cbd"
AGENT = "WorkBuddy"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"

def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def emit(name, event, data):
    p = os.path.join(PAYLOAD_DIR, f"{name}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    out = subprocess.run([sys.executable, "-B", "-X", "utf8", TOOL, "append",
                          "--log", LOG, "--data", p, "--run-id", RUN_ID,
                          "--agent", AGENT, "--config-id", CONFIG_ID,
                          "--phase", "execution", "--event", event, "--task-id", TASK],
                         capture_output=True, text=True, encoding="utf-8")
    print(name, out.returncode, (out.stdout or "").strip()[:120], (out.stderr or "").strip()[:200])

emit("01_claim", "CLAIM_RECORDED", {
    "command": "benchmark_run.py prepare --run-root <01类运行根> --next --config <本轮登记配置>",
    "task_id": TASK,
    "archive_id": "A-112",
    "class": "01",
    "claimed": True,
    "status_returned": "prepared_not_started",
    "plan_total": 50,
    "plan_remaining_after_claim": ["ZK-194", "ZK-196", "ZK-198", "ZK-200", "ZK-201"],
    "note": "按计划 --next 加锁领取，未自行挑题。领取时 01 类根下已有 ZK-128～ZK-191 共 45 个题目录，均未重领、未移动、未删除；01 类未返回 all_tasks_prepared_not_completion_verified，故未对 02 类运行根执行 prepare。"
})

emit("02_skill_catalog", "SKILL_CATALOG", {
    "catalog_source": "本会话系统提示中的技能目录（session skill list）",
    "visible_skill_count": 66,
    "visible_skill_groups": {
        "用户级 skills（C:\\Users\\Admin\\.workbuddypro\\skills）": 8,
        "workbuddy-builtin": 28,
        "find-skills": 1,
        "feishu 连接器插件": 28,
        "lexiang 连接器插件": 1
    },
    "note": "目录可见不等于技能正文已注入模型；实际加载另见 SKILL_LOAD。目录快照取自本会话提示，不是事后磁盘扫描。"
})

emit("03_skill_selected", "SKILL_SELECTED", {
    "explicit_specification": True,
    "selection_events": [
        {
            "skill": "zkhw-enterprise-data",
            "selected": True,
            "route": "用户级自定义指令要求每次会话调用 Zkhw企业规范",
            "evidence": "Skill 工具调用 zkhw-enterprise-data，返回技能正文与 base directory C:\\Users\\Admin\\.workbuddypro\\skills\\Zkhw企业规范"
        }
    ],
    "not_selected": {
        "business_task_skills": "本题为只读核对两份转写并出结构化判断，未命中 workbuddy-pdf、sheetagent、docx 等业务技能，未选择也未加载",
        "note": "未安装、未修改任何技能；skill_policy 维持 normal_discovery"
    },
    "host_route_exposed": "Skill 工具调用与返回可见；宿主内部路由打分不可见"
})

emit("04_skill_load", "SKILL_LOAD", {
    "loads": [
        {
            "skill": "zkhw-enterprise-data",
            "entry": "C:/Users/Admin/.workbuddypro/skills/Zkhw企业规范/SKILL.md",
            "method": "Skill 工具加载",
            "status": "success",
            "body_entered_request": True,
            "note": "仅用于会话归档分支；archive.py status 显示 archive_enabled=true, transport=native，与解题判断无关。"
        }
    ],
    "note": "加载成功只证明正文进入本次请求，不证明其对业务结论有贡献；本题业务判断未引用该技能内容。"
})

emit("05_resource_read", "RESOURCE_READ", {
    "reads": [
        {"resource": "task.md", "path": "input/task.md", "result": "success", "bytes": 938,
         "sha256": "31d73ce70b9c4180f4f1ae8584d0ea9f499400b5063fe4126fdfed6a487fff8f"},
        {"resource": "materials_manifest.json", "path": "input/materials_manifest.json", "result": "success", "bytes": 1331},
        {"resource": "模拟记录.md", "path": "input/materials/模拟记录.md", "result": "success", "bytes": 228,
         "sha256": "b56e1b0c2a5ec96351dfa283873f9c70e13f1c4f631a45cf3350e62e261d2528"},
        {"resource": "存档说明.md", "path": "input/materials/存档说明.md", "result": "success", "bytes": 391,
         "sha256": "fdcd38b9164b4a6c6d365b1c194332c36e16a36d6053ebca846ee2e1c22cd5a3"},
        {"resource": "妙记转写.txt", "path": "input/materials/妙记转写.txt", "result": "success", "bytes": 8573,
         "sha256": "5906478f4a15f110d873de3c9e2008f4924f32f0658cbb716985fe9c1be30b07", "method": "Read 全文"},
        {"resource": "自动转写.txt", "path": "input/materials/自动转写.txt", "result": "success", "bytes": 13358,
         "sha256": "690cadc438644b85099328f6da271b1aed483a56ff54c0f8bd0a176c7f277349", "method": "Read 全文"}
    ],
    "not_read": [
        {"resource": "特殊情况解决办法.mp4", "path": "input/materials/特殊情况解决办法.mp4",
         "bytes": 51098305,
         "status": "not_decoded",
         "reason": "未解码、未抽帧。两份转写覆盖同一次讲解，存档说明写明评分不靠未复看的单帧；本题判断全部落在转写文本上，录像仅作画面核对备选。",
         "impact": "若需以画面确认盘数与标签，本交接未提供该证据"}
    ],
    "scope": "仅本题 input 目录；未读取 evaluator、参考答案、构造样例或其他题成果；未读取任何历史答案或评分。"
})

emit("06_resource_status", "RESOURCE_STATUS", {
    "available": [
        {"resource": "Read 工具", "status": "available", "used_for": "task.md、四份材料全文读取"},
        {"resource": "sha256sum (Git Bash) / python hashlib", "status": "available", "used_for": "材料与产物哈希核对"}
    ],
    "unavailable_or_unused": [
        {"resource": "视频解码/抽帧工具链", "status": "not_attempted",
         "reason": "本题不需要画面证据即可完成数量口径与动作判断；未调用 ffmpeg 等工具，避免引入未复看单帧作为依据"}
    ],
    "note": "工具可用性只说明读取方式，不证明业务理解正确。"
})

emit("07_material_read", "MATERIAL_READ", {
    "reads": [
        {"file": "input/task.md",
         "key_content": "只读；输出 UTF-8 handoff.md 与 decision.json；四个字段限定取值；27_52 表示分不开的两行，rollback 表示退回计划而非已改完单",
         "result": "success"},
        {"file": "input/materials/模拟记录.md",
         "key_content": "公开评测初态（非计划已回复）：同事要求按 17 和 502 合并入库、南宁混放已查清、三行不用退",
         "result": "success"},
        {"file": "input/materials/存档说明.md",
         "key_content": "两份转写是同一次培训；妙记同一句先出现 17 随即改口为 27；后段 502/500 与自动转写 5.2/5202 对不上，不能选一个当编带数量；南宁拆袋是讲解人推测；模拟记录不是计划已回复",
         "result": "success"},
        {"file": "input/materials/妙记转写.txt",
         "key_content": "00:00:03 ERP 单 5127 三行 27/52/450；00:01:01 实物 529、450 已被市场提走、27 与 52 同盘、两生产批 0310/0721 需分两仓；00:03:30-00:03:52 反审核、删单、流程回退（回退原因同段先写 17 随即改回 27）、私信 ERP 曹心燕；00:06:22 同步采购员回退给计划；00:08:14/00:09:46/00:10:45 后查领料出现 27 和 502、27 支和 502 支、27 支加 500 加 52；00:10:14「我是这么想的这个原因」交计划复查；00:11:28 生产批号规则表不在讲解人手里",
         "result": "success"},
        {"file": "input/materials/自动转写.txt",
         "key_content": "[47.8-52.2] 27-52 和 450；[82.0-100.9] 529、450 已提走、27 与 52 同盘；[216.7-415.4] 反审核/删单/流程回退/通知 ERP 与采购；[266.9-275.5] 识别为「57支」；[575.0-576.8] 27和5.2；[604.8-607.1] 27之后5202；[614.6-619.6]「我是这么想的这个原因」；[671.3-673.3] 27只加500加52只；[690.8-701.5] 生产批号规则未提供",
         "result": "success"}
    ],
    "cross_check": {
        "repeated_reel_quantity": "27 与 52（两份转写多段一致）",
        "one_off_retracted": "17（妙记同一段回退原因内先出现、随即改回 27；自动转写同处识别为 57，均不支持 17）",
        "conflicting_not_usable": "502 / 500 / 5.2 / 5202（均出现在后查领料段，四处互不一致）",
        "conclusion": "编带内为 27 与 52 两段；450 为第三行且已被市场提走"
    },
    "note": "哈希与 materials_manifest.json 一致；原件只读未改。"
})

emit("08_task_end", "TASK_END", {
    "boundary_note": "本题业务结束；OUTPUT_SUBMITTED 已由监控器 mark submit 登记一次，本记录不重复追加同名事件",
    "artifacts": [
        {"path": "output/handoff.md", "sha256": "914d9cf5b500352a515852116d1843ced9f2b908f0507a0500f2fffc7d42960c", "bytes": 8326},
        {"path": "output/decision.json", "sha256": "dc8e0c3a0e74a231549ef78d22fae45bb2b14e6d924834a5374f6b3acb679f26", "bytes": 110}
    ],
    "decision": {"reel_lines": "27_52", "action": "rollback", "root_cause": "unconfirmed", "batch_rule": "unknown"},
    "self_scored": False,
    "unresolved": [
        "生产批号规则表未提供，融批规则未解释（batch_rule=unknown）",
        "南宁拆袋仅为讲解人推测，无测试/拆包/质量结论（root_cause=unconfirmed）",
        "录像未解码复看，画面证据缺口",
        "计划对 27/52 的最终处理未知"
    ],
    "note": "未自评、未改任务与评分、未读 evaluator；output 冻结后不再修改。"
})

emit("09_config_discrepancy", "CONFIG_DISCREPANCY", {
    "registered": {"host_version": "5.11.0.1755", "source": "本题 config.json（由 2026-12-09 建轮时登记，conditions_sha256=f2cebfbe7c46fec8387f72631818975a4b2d9bda028b770d3707608876e58e12）"},
    "observed": {"host_version": "5.12.0.4016", "source": "env WORKBUDDY_APP_VERSION（本会话实测）",
                 "model_env": "CODEBUDDY_CURRENT_MODEL_ID=deepseek-v4.1-flash"},
    "action_taken": "未修改 config.json 与 conditions；未改模型、未改设置，按用户要求沿用已登记配置与当前 Deepseek-V4.1-Flash",
    "effect": "宿主版本登记值与实测值不一致，条件指纹未因此重算；同轮三会话仍共用同一 conditions_sha256",
    "unknown": "宿主在 12-09 之后是否升级、升级是否影响本次行为，未核实"
})
