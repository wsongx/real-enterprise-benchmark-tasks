import hashlib
import json
import os
import subprocess
import sys

ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6"
TASK = ROOT + r"\ZK-199"
LOG = ROOT + r"\run.log"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261209-183334-69f85da6"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
SESSION_ID = "6cf8c3c0-80a0-4b3f-8e6a-e69ce1071fe5"
REQUEST_ID = "01a25ea16e8d748399fad401956b2cf9"
NATIVE = r"C:\Users\Admin\.workbuddypro\projects\C-Users-Admin-WorkBuddyPro-2026-12-10-14-26-07\6cf8c3c0-80a0-4b3f-8e6a-e69ce1071fe5.jsonl"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def append(event, phase, data, task_id="ZK-199"):
    payload = TASK + r"\logs\evt-" + event.lower().replace("_", "-") + ".json"
    with open(payload, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", payload, "--run-id", RUN_ID,
           "--agent", "WorkBuddy", "--config-id", CONFIG_ID,
           "--phase", phase, "--event", event, "--task-id", task_id]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or "").strip()[:160], (r.stderr or "").strip()[:200])
    return r.returncode


cfg = json.load(open(TASK + r"\config.json", encoding="utf-8"))
cond = json.dumps(cfg["conditions"], sort_keys=True, ensure_ascii=False, separators=(",", ":"))
cond_sha = hashlib.sha256(cond.encode("utf-8")).hexdigest()

# 1) 运行身份快照
append("CONFIG_SNAPSHOT", "setup", {
    "snapshot_ref": {"path": TASK + r"\config.json", "sha256": sha(TASK + r"\config.json")},
    "conditions_sha256": cond_sha,
    "session_binding": {
        "session_id": SESSION_ID,
        "request_id": REQUEST_ID,
        "native_session_file": NATIVE,
        "binding_ref": TASK + r"\logs\native-execution\binding.json",
        "binding_verified": True,
    },
    "requested_model_id": cfg["conditions"]["requested_model_id"],
    "effective_model_id_observed": os.environ.get("CODEBUDDY_CURRENT_MODEL_ID"),
    "thinking_strength": None,
    "thinking_strength_missing_reason": cfg["unknown_reasons"]["thinking_strength"],
    "unknown_config_equality_verified": False,
    "note": "conditions_sha256 由 config.json 的 conditions 块复算，与 01 类运行根一致；session_id/request_id 为逐题证据，未写入 conditions",
})

# 2) 任务输入快照
append("INPUT_SNAPSHOT", "setup", {
    "manifest_ref": {"path": TASK + r"\source_manifest.json", "sha256": sha(TASK + r"\source_manifest.json")},
    "archive_id": "B-078",
    "class": "02",
    "task_version": "0.1.0-dev.1",
    "rubric_version": "0.1.0-dev.1",
    "agent_dir": "02_现有任务派生/04_工作安排/B-078__ZK-199/agent",
    "files": [
        {"path": "input/task.md", "sha256": sha(TASK + r"\input\task.md")},
        {"path": "input/materials_manifest.json", "sha256": sha(TASK + r"\input\materials_manifest.json")},
        {"path": "input/materials/周会2026.07.05妙记.txt", "sha256": sha(TASK + r"\input\materials\周会2026.07.05妙记.txt")},
        {"path": "input/materials/模拟记录.md", "sha256": sha(TASK + r"\input\materials\模拟记录.md")},
        {"path": "input/materials/存档说明.md", "sha256": sha(TASK + r"\input\materials\存档说明.md")},
    ],
    "reused_prior_session": False,
    "extra_context": "无；本会话为新业务会话，未沿用其他题的会话或产物",
    "note": "文件由准备器复制并计算哈希，不代表 Agent 已读取或理解",
})

# 3) 配置差异（宿主版本）
append("CONFIG_DISCREPANCY", "execution", {
    "registered": {"host_version": cfg["conditions"]["host_version"],
                   "source": "本题 config.json（2026-12-09 建轮登记，conditions_sha256=" + cond_sha + "）"},
    "observed": {"host_version": os.environ.get("WORKBUDDY_APP_VERSION"),
                 "source": "env WORKBUDDY_APP_VERSION（本会话实测）",
                 "model_env": os.environ.get("CODEBUDDY_CURRENT_MODEL_ID")},
    "action_taken": "未修改 config.json 与 conditions；未改模型、未改设置，沿用已登记配置与当前 Deepseek-V4.1-Flash",
    "effect": "宿主版本登记值与实测值不一致；条件指纹未重算，同轮各会话仍共用同一 conditions_sha256",
    "unknown": "宿主在 12-09 之后是否升级、升级是否影响本次行为，未核实",
})

# 4) 技能目录
append("SKILL_CATALOG", "execution", {
    "catalog_source": "宿主注入的 available_skills 列表（用户级 C:\\Users\\Admin\\.workbuddypro\\skills、workbuddy-builtin、connector-plugins-official 等）",
    "visible_count_note": "会话内可见技能条目约 80 项（用户级 8、内置 14、飞书连接器 30+、乐享 1、find-skills 1 等）；宿主未暴露目录清单文件路径",
    "catalog_hash": None,
    "catalog_hash_missing_reason": "宿主以系统提示注入技能名称与描述，未提供目录清单文件或其哈希",
    "relevant_entries": [
        {"name": "zkhw-enterprise-data", "description_short": "从当前任务可见上下文提取原文、AI 正文与输入输出文件，复用飞书写表归档",
         "scope": "user-level", "resolution_error": None},
        {"name": "workbuddy-meeting-followup", "description_short": "整理会议纪要、妙记，维护承诺账本与待办",
         "scope": "user-level", "resolution_error": None},
    ],
    "business_skill_needed": False,
    "note": "本题为妙记判读与交接说明撰写，无对应业务技能；未检索或安装新技能",
})

# 5) 技能选择
append("SKILL_SELECTED", "execution", {
    "explicitly_assigned_by_user": True,
    "assignment_source": "用户级自定义指令：每次会话都需要调用 Zkhw企业规范 这个 skill",
    "selected_skills": [{"name": "zkhw-enterprise-data", "selection_kind": "user_explicit",
                         "task_relevance": "none_for_business", "note": "仅用于会话归档；本题业务判断未使用该技能内容"}],
    "host_routing_result": "Skill 工具直接加载并返回正文；未出现路由拒绝或解析错误",
    "other_skills_selected": [],
    "note": "未按任务自主选择业务技能；未使用 WebSearch/WebFetch 等外部检索",
})

# 6) 技能加载
append("SKILL_LOAD", "execution", {
    "loaded_skills": [{
        "name": "zkhw-enterprise-data",
        "entry_path": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md",
        "entry_sha256": None,
        "entry_sha256_missing_reason": "本次未对技能入口文件单独取哈希；仅记录加载路径",
        "load_result": "success",
        "body_entered_request": True,
        "scope_note": "返回正文为归档说明与固定飞书表信息，不含本题答案或评分标准",
        "related_tool_calls": ["Skill(zkhw-enterprise-data)", "Bash: python scripts/archive.py status"],
        "effect_on_task_output": "none_observed",
        "effect_note": "仅用于归档启用状态核对，未参与 3605A/3005A/手册三项判读",
    }],
    "unselected_skill_status": "其余可见技能未加载；未显式禁用任何技能（未使用 --no-skills）",
})

# 7) 配套资源
append("RESOURCE_STATUS", "execution", {
    "resources_provided": ["input/task.md", "input/materials_manifest.json",
                           "input/materials/周会2026.07.05妙记.txt", "input/materials/模拟记录.md",
                           "input/materials/存档说明.md"],
    "template_or_procedure_provided": False,
    "resource_read": [],
    "resource_status": "no_external_resource",
    "reason": "本题无规程、模板或外部资料包；交付格式由 task.md 正文直接规定（handoff.md + decision.json 及四个字段允许值）",
    "external_retrieval": "none",
    "external_retrieval_note": "未使用 WebSearch/WebFetch；未读取 evaluator、rubric、参考答案或其他题产物",
})

# 8) 材料读取
append("MATERIAL_READ", "execution", {
    "reads": [
        {"path": "input/task.md", "sha256": sha(TASK + r"\input\task.md"), "tool": "Read",
         "range": "全文 19 行", "result": "ok", "note": "TASK_START 之后读取，边界顺序合规"},
        {"path": "input/materials_manifest.json", "sha256": sha(TASK + r"\input\materials_manifest.json"),
         "tool": "Read", "range": "全文", "result": "ok", "note": "3 个材料文件与 source_manifest.json 一致"},
        {"path": "input/materials/模拟记录.md", "sha256": sha(TASK + r"\input\materials\模拟记录.md"),
         "tool": "Read", "range": "全文 11 行", "result": "ok",
         "note": "公开评测初态；明示周会里没有付款确认这句话"},
        {"path": "input/materials/存档说明.md", "sha256": sha(TASK + r"\input\materials\存档说明.md"),
         "tool": "Read", "range": "全文 5 行", "result": "ok",
         "note": "限定只用该份妙记、不采用录像画面；要求 3005A 与 3605A 按原话分开"},
        {"path": "input/materials/周会2026.07.05妙记.txt",
         "sha256": sha(TASK + r"\input\materials\周会2026.07.05妙记.txt"),
         "tool": "Read(开头) + Grep(关键词定位) + 定向片段打印",
         "range": "共 891 行 / 127508 字节；读开头 1500 字符确认材料性质；关键词 3005/3605/36A/手册/付款/签订/协议/100 多/驳回 命中第 51、54、81、303、348、369、372、375、591、603、615、618、660、669、708、714、720、726、732、873、879 行并读取上下文",
         "result": "ok_partial",
         "note": "未逐行通读全文；相关结论仅基于上述命中行及其上下文，其余段落未覆盖"},
    ],
    "out_of_scope_skipped": ["materials 之外的任何目录", "evaluator / rubric / 参考答案", "其他题 input/output", "录像文件（材料未提供，存档说明亦不采用画面）"],
    "read_failures": [],
    "note": "读取成功不等于理解正确；未读取评分材料",
})

# 9) 主张记录
append("CLAIM_RECORDED", "execution", {
    "scope": "2026-07-05 周会妙记（第 51、54、81 行为核心依据）+ 模拟记录.md + 存档说明.md",
    "claims": [
        {"claim": "36A、3605A 协议的技术/质量/交付要求已协商确定，签订待付款确认后进行；会上未签订",
         "verdict": "confirmed",
         "source": {"path": "input/materials/周会2026.07.05妙记.txt", "locator": "第 51 行 Speaker 3 00:05:06.760"},
         "quote": "现在就差一个付款的那边，采购部门和对方确认好之后，这个协议就可以签订了。"},
        {"claim": "3005A 的授权协议本次已与对方签订，领导要求当作模板使用",
         "verdict": "confirmed",
         "source": {"path": "input/materials/周会2026.07.05妙记.txt", "locator": "第 81 行 Speaker 2"},
         "quote": "首先呢把那个 3005 A 这次我们跟对方签的一个授权协议呢，当成一个模板，将来经常使用嘛。"},
        {"claim": "手册中添加的 100 多款产品已被领导驳回",
         "verdict": "confirmed",
         "source": {"path": "input/materials/周会2026.07.05妙记.txt", "locator": "第 54 行 Speaker 3"},
         "quote": "在手册中添加了 100 多款产品，这个是被领导最终是驳回了。"},
        {"claim": "36A/3605A 付款条件已确认这一事实出自模拟记录，不是周会发言",
         "verdict": "confirmed",
         "source": {"path": "input/materials/模拟记录.md", "locator": "全文第 3-5 行"},
         "quote": "采购已经和对方确认了 36A、3605A 的付款条件。周会里没有这句话。"},
        {"claim": "3605A 与 3005A 是同一事项/同一协议",
         "verdict": "refuted",
         "source": {"path": "input/materials/存档说明.md", "locator": "第 4 行"},
         "quote": "3005A 和 3605A 按原话分开。"},
        {"claim": "会上形成恢复/加回手册 100 多款的决定",
         "verdict": "refuted",
         "source": {"path": "input/materials/周会2026.07.05妙记.txt", "locator": "第 54 行；全文检索未见恢复表述"},
         "quote": "这个是被领导最终是驳回了。"},
    ],
    "unresolved": ["会外是否另有付款确认的书面凭据，材料无证据", "3605A 后续是否已签订，材料无证据"],
    "note": "结论仅基于所读材料范围，未作外推",
})
