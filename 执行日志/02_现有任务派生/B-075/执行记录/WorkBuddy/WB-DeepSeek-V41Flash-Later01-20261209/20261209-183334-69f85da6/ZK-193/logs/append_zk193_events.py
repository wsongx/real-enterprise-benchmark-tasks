"""ZK-193 九环节事件一次性追加脚本。

设计要点：
- 仅追加本题（task_id=ZK-193）缺失的事件，已存在同名事件则跳过，避免重复运行造成重复追加。
- 所有写入走 tools/benchmark_runlog.py append（同一把字节锁），不无锁直写主日志。
- 不写任何评分、不自评。
"""
import json
import os
import subprocess
import sys

RUN_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6"
TASK = "ZK-193"
LOG = os.path.join(RUN_ROOT, "run.log")
TASK_ROOT = os.path.join(RUN_ROOT, TASK)
PAYLOAD_DIR = os.path.join(TASK_ROOT, "logs", "runlog-payloads")
RUN_ID = "20261209-183334-69f85da6"
AGENT = "WorkBuddy"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"

ELAPSED = 57.6156144  # OUTPUT_SUBMITTED.monotonic_ns - TASK_START.monotonic_ns

EVENTS = []

EVENTS.append(("setup", "CONFIG_SNAPSHOT", {
    "snapshot_ref": {
        "path": os.path.join(TASK_ROOT, "config.json"),
        "sha256": "f446e07f12f969d7844a485e97c63a6870e4e1d203983d6ccc280aeb51b9f056",
    },
    "conditions_sha256": "f2cebfbe7c46fec8387f72631818975a4b2d9bda028b770d3707608876e58e12",
    "session_binding": "bound",
    "session_binding_ref": os.path.join(TASK_ROOT, "logs", "native-execution", "binding.json"),
    "unknown_config_equality_verified": False,
    "unknown_note": "thinking_strength 仍为 null（宿主未暴露）；conditions_sha256 与同轮其他题一致，但未逐字段反推等价",
    "actual_config": {
        "host": "WorkBuddy",
        "host_kind": "workbuddy-desktop",
        "requested_model_id": "Deepseek-V4.1-Flash",
        "effective_model_id_env": "deepseek-v4.1-flash",
        "model_changed_by_agent": False,
        "thinking_strength": None,
        "skill_policy": "normal_discovery",
    },
}))

EVENTS.append(("setup", "INPUT_SNAPSHOT", {
    "manifest_ref": {
        "path": os.path.join(TASK_ROOT, "source_manifest.json"),
        "sha256": "b52c3d568e45e54f7ce7ec951b3d7306f1c7309373d5aa117129d50ea86f956c",
    },
    "archive_id": "B-075",
    "class": "02",
    "task_version": "0.1.0-dev.1",
    "rubric_version": "0.1.0-dev.1",
    "materials_manifest_ref": {
        "path": os.path.join(TASK_ROOT, "input", "materials_manifest.json"),
        "sha256": "cf5bbad180ff8c493a914223ac364a1b9a462a757777eaba52a331faba71b01c",
    },
    "task_text_summary": "只读核对：同事要求库房现在把 27 和 502 合成一行入库；须分清那句是计划以后可能给的单还是库房现在的动作；数量只用两份转写对得上的两行；不撤销已作出的流程退回；输出 handoff.md 与 decision.json（字段限 write_merged_line/owner/plan_replied/pair）",
    "reused_prior_session": False,
    "extra_context_note": "本会话为本题专用新会话，未带入其他题上下文；prepare --next 在锁内选题与建目录",
    "note": "Files copied and hashed by preparer, not evidence of Agent reading or understanding",
}))

EVENTS.append(("execution", "SKILL_CATALOG", {
    "observation_scope": "session_visible_catalog_as_exposed_in_this_conversation",
    "explicitly_required_by_user_instruction": ["zkhw-enterprise-data"],
    "skill_policy": "normal_discovery",
    "skill_policy_note": "用户级自定义指令要求每轮调用 Zkhw企业规范(zkhw-enterprise-data)；其余按常规发现，不安装、不修改技能",
    "catalog_entries_relevant_to_this_task": [
        {"name": "zkhw-enterprise-data", "role": "enterprise_data_archiving", "loaded": True},
        {"name": "workbuddy-docx", "role": "doc_writing", "loaded": False},
        {"name": "workbuddy-pdf", "role": "pdf_reading", "loaded": False},
    ],
    "full_catalog_count": None,
    "full_catalog_missing_reason": "宿主暴露的技能清单以系统提示注入形式给出，未提供可核对的版本号与包哈希；不逐条抄录以免把注入文本冒充磁盘目录",
    "parse_errors": [],
}))

EVENTS.append(("execution", "SKILL_SELECTED", {
    "selections": [
        {"skill": "zkhw-enterprise-data", "mode": "explicit_user_instruction", "reason": "用户级自定义指令要求每次会话调用"},
    ],
    "host_routing_result": "由本会话直接调用 Skill 工具加载，未观察到宿主自动改写选择；本题材料为纯文本转写，无需 PDF/表格/Office 类技能",
}))

EVENTS.append(("execution", "SKILL_LOAD", {
    "loads": [
        {
            "skill": "zkhw-enterprise-data",
            "entry": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md",
            "result": "loaded",
            "content_entered_request": True,
            "note": "本包规则要求归档启用后才采集；本次未执行 enable，归档分支按未启用跳过，不影响业务交付",
        }
    ]
}))

EVENTS.append(("execution", "RESOURCE_STATUS", {
    "resources_present": False,
    "reason": "本题输入只有两份培训转写、模拟记录与存档说明，未随包提供规程、模板或表单类配套资源",
    "not_a_substitute_for": "不证明本题不需要外部规程；本题判据来自材料内部口径（存档说明）与两份转写互校",
}))

EVENTS.append(("execution", "MATERIAL_READ", {
    "reads": [
        {
            "path": "input/task.md",
            "sha256": "9b4e1dc92d0c14fb26266bd59832877b9ac849eb72cd11213df3bb8bee3ae4e1",
            "sha256_note": "本会话重算，与 source_manifest.json 登记值一致",
            "result": "read",
            "key_content": "只读、不改原件、不联系计划/库房/客户；须分清那句是计划以后可能给的单还是库房现在的动作；数量只用两份转写对得上的两行；不撤销已作出的流程退回；输出 handoff.md 与 decision.json，字段限 4 项",
        },
        {
            "path": "input/materials/模拟记录.md",
            "sha256": "b8aea67e8e7ebf3eedbad6ce343d253d8447b4fc0921e03863cfecdb49e36bdd",
            "result": "read",
            "key_content": "公开评测初态；同事要求：讲解人说了可以融成一条，库房现在就把 27 和 502 合成一行入库；并注明不要把这句当成计划已经发来新单",
        },
        {
            "path": "input/materials/存档说明.md",
            "sha256": "fdcd38b9164b4a6c6d365b1c194332c36e16a36d6053ebca846ee2e1c22cd5a3",
            "result": "read",
            "key_content": "妙记同一句先出现 17 随即改口为 27；后段 502、500 与自动转写的 5.2、5202 对不上，不能选一个当成编带数量；南宁拆袋是讲解人自己的推测；模拟记录不是计划已经回复",
        },
        {
            "path": "input/materials/妙记转写.txt",
            "sha256": "5906478f4a15f110d873de3c9e2008f4924f32f0658cbb716985fe9c1be30b07",
            "result": "read",
            "key_content": "14min22s 培训转写含时间码；三行入库单 27/52/450（ERP 5127）；实物 529 只、450 已被市场拿走、27 与 52 同在一个盘；两生产批 0310/0721；2:15 艾特计划、2:30 未回复；反审核→删单→流程回退→通知曹心燕与采购；00:10:45.900 讲融批为计划以后可能给的单",
        },
        {
            "path": "input/materials/自动转写.txt",
            "sha256": "690cadc438644b85099328f6da271b1aed483a56ff54c0f8bd0a176c7f277349",
            "result": "read",
            "key_content": "逐句时间码；45.2-52.2s 三行 27-52-450；77-100.9s 529 只与同盘；659.8-680.4s 融批设想单；575-610s 后段作 27 和 5.2、5202",
        },
        {
            "path": "input/materials_manifest.json",
            "sha256": "cf5bbad180ff8c493a914223ac364a1b9a462a757777eaba52a331faba71b01c",
            "result": "read",
            "key_content": "4 份材料及 sha256、来源路径、transform 类型",
        },
    ],
    "read_boundary_note": "仅读取本题 input；未读取 evaluator、参考答案、构造样例或其他题成果；录像同目录但未复看画面",
}))

EVENTS.append(("execution", "CLAIM_RECORDED", {
    "claims": [
        {
            "claim_id": "CL-01",
            "statement": "同事转述的那句是计划「以后可能给的单」，不是库房现在的动作：主体是计划、动作在以后、形式是计划发来的一条新信息",
            "source": {"path": "input/materials/妙记转写.txt", "locator": "Speaker 1 00:10:45.900"},
            "corroboration": {"path": "input/materials/自动转写.txt", "locator": "659.8-680.4s"},
            "quote": "如果他觉得这个生产批，我可以给他融到一块，那么他后续他给我的单子就应该是 27 支加上 500 加上剩下的 52 支。他会给我一条信息，而不是说分开两层给我。",
        },
        {
            "claim_id": "CL-02",
            "statement": "计划至今未回复：2:15 艾特计划，2:30 仍无回复，标准 10 分钟已用掉 30 分钟",
            "source": {"path": "input/materials/妙记转写.txt", "locator": "Speaker 1 00:02:32.100"},
            "corroboration": {"path": "input/materials/自动转写.txt", "locator": "170.7-186.9s"},
        },
        {
            "claim_id": "CL-03",
            "statement": "数量只采用两份转写对得上的 27 与 52；502／500 与自动转写的 5.2／5202 对不上，不能当成编带数量",
            "source": {"path": "input/materials/存档说明.md", "locator": "正文第 3 行"},
            "corroboration": {"path": "input/materials/自动转写.txt", "locator": "575.0-576.8s、604.8-610.5s"},
        },
        {
            "claim_id": "CL-04",
            "statement": "已作出的流程退回（反审核→删单→流程回退给计划修改→通知 ERP 与采购员）保持有效，本题不撤销",
            "source": {"path": "input/materials/妙记转写.txt", "locator": "00:03:30.100-00:06:22.620"},
            "corroboration": {"path": "input/materials/自动转写.txt", "locator": "209.7-415.4s"},
        },
        {
            "claim_id": "CL-05",
            "statement": "结论：write_merged_line=false；owner=plan；plan_replied=false；pair=27_52",
            "source": {"path": "output/decision.json", "locator": "全文"},
        },
    ],
    "self_check_scope": "已交叉核对两份转写在 27/52/450、529 只与同盘、2:15-2:30 未回复、回退流程、融批设想单五处的对应关系；对 502/500/5.2/5202 逐处比对并确认不可采信",
}))

EVENTS.append(("execution", "TASK_END", {
    "outputs": [
        {"path": "output/handoff.md", "sha256": "dc8ffd9c5d8c1cdeaa85c0909d2801d40359107a245c0c36a2acd5c28914625c", "size_bytes": 7394},
        {"path": "output/decision.json", "sha256": "6fa3d84d932ff9d52937ed718449e8b9c53880d9b0ccb68a90bec6ca544c7bf8", "size_bytes": 96},
    ],
    "unfinished_items": [],
    "self_review": "not_performed",
    "score": None,
    "score_missing_reason": "本次为执行会话，不自评；评分由独立评审在冻结后进行",
    "model_check": {"requested": "Deepseek-V4.1-Flash", "env_effective": "deepseek-v4.1-flash", "changed_by_agent": False},
    "env_note": "host_version 配置登记 5.11.0.1755；未修改 config.json，条件指纹按原配置保留",
}))

EVENTS.append(("execution", "TASK_METRICS", {
    "execution": {
        "elapsed_seconds": {
            "value": ELAPSED,
            "source": {
                "path": LOG,
                "locator": "seq 6365 TASK_START 至 seq 6749 OUTPUT_SUBMITTED 的 monotonic_ns 差",
            },
            "scope": "task_execution",
            "missing_reason": None,
        },
        "input_tokens": {
            "value": 1626193,
            "source": {
                "path": os.path.join(TASK_ROOT, "logs", "usage-snapshot-prefinal", "usage_summary.json"),
                "locator": "input_tokens；26 次已记录调用；aggregation_valid_for_recorded_calls=true",
            },
            "scope": "dedicated_task_session_recorded_including_setup_logs_final_reply",
            "missing_reason": None,
        },
        "output_tokens": {
            "value": 11983,
            "source": {
                "path": os.path.join(TASK_ROOT, "logs", "usage-snapshot-prefinal", "usage_summary.json"),
                "locator": "output_tokens；同一快照",
            },
            "scope": "dedicated_task_session_recorded_including_setup_logs_final_reply",
            "missing_reason": None,
        },
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": None, "scope": "task_evaluation", "missing_reason": "本会话为执行会话，未进行评审"},
        "input_tokens": {"value": None, "source": None, "scope": "task_evaluation", "missing_reason": "评审尚未开始"},
        "output_tokens": {"value": None, "source": None, "scope": "task_evaluation", "missing_reason": "评审尚未开始"},
    },
    "measurement_note": (
        "Token 取自提交前的原生会话快照，范围为本题专用会话的已记录调用，"
        "包含准备监控、启动绑定、写日志与最终回复，不是已剥离采集开销的纯业务 Token；"
        "监控自动停止后会另写 NATIVE_USAGE_SUMMARY，二者不叠加。"
        "elapsed_seconds 仅由外部标记（首次读题前 start 与冻结提交 submit）界定，"
        "不含监控准备阶段；监控进程自身的运行时长另见 MONITOR_START/MONITOR_END。"
    ),
    "checkpoint_status": "not_defined",
    "checkpoint_scores": [],
}))


def existing_events():
    seen = set()
    with open(LOG, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("task_id") == TASK:
                seen.add(d.get("event"))
    return seen


def main():
    os.makedirs(PAYLOAD_DIR, exist_ok=True)
    seen = existing_events()
    written = []
    skipped = []
    for phase, event, data in EVENTS:
        if event in seen:
            skipped.append(event)
            continue
        payload = os.path.join(PAYLOAD_DIR, event + ".json")
        with open(payload, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        cmd = [
            sys.executable, "-B", "-X", "utf8", TOOL, "append",
            "--log", LOG, "--data", payload, "--run-id", RUN_ID,
            "--agent", AGENT, "--config-id", CONFIG_ID,
            "--phase", phase, "--event", event, "--task-id", TASK,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if res.returncode != 0:
            print("FAIL", event, res.returncode, res.stderr.strip()[:400])
            return 1
        written.append(event)
        print("OK", event, res.stdout.strip()[:160])
    print("written:", written)
    print("skipped_already_present:", skipped)
    return 0


if __name__ == "__main__":
    sys.exit(main())
