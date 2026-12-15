# -*- coding: utf-8 -*-
"""ZK-017 主日志批量写入（经 benchmark_runlog.py append 加锁写入，不直接改 run.log）"""
import hashlib
import json
import os
import subprocess
import sys

RUNLOG = r"D:\project\benchmark\tools\benchmark_runlog.py"
LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\run.log"
TASK = "ZK-017"
RUN_ID = "20261127-103141"
CONFIG = "WB-DeepSeek-V41Flash"
INPUT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\ZK-017\input"
TASKDIR = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\ZK-017"
TMP = os.path.join(TASKDIR, "logs", "runlog-data")
os.makedirs(TMP, exist_ok=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def append(event, phase, data, task_id=TASK):
    p = os.path.join(TMP, "%s.json" % event.lower())
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    cmd = [sys.executable, "-B", "-X", "utf8", RUNLOG, "append",
           "--log", LOG, "--data", p, "--run-id", RUN_ID,
           "--agent", "WorkBuddy", "--config-id", CONFIG,
           "--phase", phase, "--event", event, "--task-id", task_id]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or "").strip()[:200], (r.stderr or "").strip()[:200])


def build_input_files():
    files = []
    for root, _dirs, names in os.walk(INPUT):
        for n in sorted(names):
            fp = os.path.join(root, n)
            rel = os.path.relpath(fp, INPUT).replace("\\", "/")
            files.append({"path": "input/" + rel, "sha256": sha256(fp),
                          "size_bytes": os.path.getsize(fp)})
    return sorted(files, key=lambda x: x["path"])


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "setup"
    if stage == "setup":
        append("CONFIG_SNAPSHOT", "setup", {
            "config_ref": r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141\config.json",
            "config_ref_note": "根 config.json 由首题创建，本次不覆盖；本事件记录本会话实际条件并与根配置核对一致",
            "run_id": RUN_ID,
            "config_id": CONFIG,
            "config_label_note": "config_id 为实验条件标签，非宿主实际模型 ID",
            "agent_name": "WorkBuddy",
            "host_version": "5.11.0.1755",
            "host_version_source": r"C:\Users\Admin\.workbuddypro\last-launch.json（与根配置一致）",
            "session_id": "bce508c2-c8e4-404f-a2ee-fb9d47dcd835",
            "session_id_source": "CODEBUDDY_SESSION_ID 环境变量；原生 JSONL 文件名与所在目录名一致",
            "native_file": r"C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-11-27-11-08-32\bce508c2-c8e4-404f-a2ee-fb9d47dcd835.jsonl",
            "workspace": "C:/Users/Admin/WorkBuddyPro/2026-11-27-11-08-32",
            "dedicated_session": True,
            "selected_model_label": "DeepSeek-V4.1-Flash",
            "selected_model_source": "宿主会话系统提示中的模型说明（非原生记录）",
            "request_model_id": None,
            "request_model_id_missing_reason": "会话准备阶段原生 JSONL 未暴露请求模型 ID；由监控 NATIVE_EVENT 补记",
            "thinking_strength": None,
            "thinking_strength_missing_reason": "宿主界面未在原生记录中暴露思考档位，未估算",
            "tools_exposed_note": "工具清单取自本会话实际暴露的工具定义，不等于全部权限已授权",
            "mcp_connectors_connected": ["feishu"],
            "approval_mode": None,
            "approval_mode_missing_reason": "未取得可验证的权限模式字段",
            "budget": {"wall_clock_minutes_per_task": 30, "tool_calls_per_task": 100,
                       "host_enforced": None,
                       "host_enforced_missing_reason": "宿主未暴露强制预算开关；预算为执行者自律上限"},
            "input_isolation": {"declared": "业务访问范围仅本题 input；运行配置与采集说明为操作所需资料",
                                "mount_level_isolation": False,
                                "note": "无挂载级隔离，目录分开不等于强隔离"},
            "changed_vs_root_config": [],
        })
        append("INPUT_SNAPSHOT", "setup", {
            "task_id": TASK,
            "task_version": "0.3.0-dev.2",
            "task_set": "real-enterprise-v0.3",
            "task_set_version": "0.3.0-dev.2",
            "task_version_note": "按本题实际输入记录；不把集合版本写成全部单题版本",
            "user_instruction_verbatim": "读取 D:\\project\\benchmark\\docs\\WorkBuddy新增八题执行说明.md，按文档执行并启用监控。本次只执行 ZK-017。本轮运行根：D:\\project\\benchmark测试\\执行\\WorkBuddy\\WB-DeepSeek-V41Flash\\20261127-103141 保持本轮模型和思考设置，只新建本题目录，共用根目录唯一 run.log，保留已有结果；本题目录已存在则停止，不覆盖。首次读取题面或材料前 mark start，冻结 output 时 mark submit。完整记录九环节，本会话只执行任务，不自评、不读取其他题答案或评分。最终给出产物、run.log、监控目录和完整 PowerShell stop 命令。",
            "input_root": os.path.join(TASKDIR, "input"),
            "export_tool": r"D:\project\benchmark\tasks\real-enterprise-v0.3\prepare_task.py",
            "export_command": 'python -B -X utf8 prepare_task.py ZK-017 --out "<runRoot>\\ZK-017\\input"',
            "exported_before_mark_start": True,
            "export_note": "导出仅写入文件，未读取题面或材料内容；mark start 在首次读取 task.md 之前实际执行",
            "files": build_input_files(),
            "reused_history_session": False,
            "extra_context": "仅读取本题 input 与运行协议文档（新增八题执行说明、监控采集使用说明、运行日志格式）；未读取其他题目录、旧产物、评分或 evaluator",
        })
        append("SKILL_CATALOG", "setup", {
            "user_level_dir": r"C:\Users\Admin\.workbuddypro\skills",
            "user_level_entries": ["competitive-situation-assessment", "workbuddy-book-to-skill",
                                   "workbuddy-ceo-commitments", "workbuddy-meeting-followup",
                                   "workbuddy-work-memory", "workflow-data-package-update",
                                   "ym-computer-use", "deeptacit-zkhw-daily-work-skill"],
            "builtin_dir": "workbuddy-builtin（随宿主内置）",
            "builtin_entries_sample": ["workbuddy-docx", "workbuddy-pptx", "workbuddy-sheetagent",
                                       "workbuddy-pdf", "workbuddy-office-routing", "tencent-xmind",
                                       "workbuddy-finance-skill", "recommend-connectors",
                                       "recommend-experts", "skill-creator"],
            "plugin_dirs": [r"C:\Users\Admin\.workbuddypro\plugins\cache\workbuddy-connector-plugins-official\feishu",
                            r"C:\Users\Admin\.workbuddypro\plugins\cache\codebuddy-plugins-official\find-skills"],
            "deeptacit_note": "deeptacit-zkhw-daily-work-skill 在磁盘目录中存在，但按用户设置 skillOverrides 为 user-invocable-only，不出现在模型可调用清单",
            "resolution_errors": [],
            "visibility_note": "目录与清单为会话可见性快照；目录可见不等于被路由选中或正文注入模型",
        })
        append("SKILL_STATUS", "setup", {
            "explicitly_named_by_user": False,
            "auto_routed_by_host": False,
            "selected_skill": None,
            "loaded_skill": None,
            "skill_tool_invoked": False,
            "reason": "本题为静态存档的跨群故障区分与排查交接，交付物为 answer.md 文本；会话未显式点名技能，宿主亦未自动路由技能。未调用 Skill 工具，故无 SKILL_LOAD 事件",
            "boundary": "未安装、未改造技能；未加载任何携带旧答案、evaluator 或本题专属参考结论的技能",
        })
        append("RESOURCE_STATUS", "setup", {
            "input_resource_dirs": [],
            "input_resource_note": "本题 input 内无独立规程/模板/表单类配套资源；证据为群聊存档文本与截图附件",
            "protocol_docs_read": [
                {"path": r"D:\project\benchmark\docs\WorkBuddy新增八题执行说明.md", "role": "运行安排与交付规格（操作资料，非业务材料）"},
                {"path": r"D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md", "role": "监控采集与停止流程（操作资料）"},
                {"path": r"D:\project\benchmark\tasks\real-enterprise-v0.1\运行日志格式.md", "role": "run-log-3 九环节协议（操作资料）"},
            ],
            "read_before_mark_start": True,
            "note": "上述三份为运行配置/采集说明，读取发生在 mark start 之前，不构成题面或业务材料读取",
        })
        print("setup done")
    elif stage == "read":
        append("MATERIAL_READ", "execution", {
            "path": "input/task.md",
            "sha256": "8b9e5b19a7b67e4bdce92f5c7ed3d95ec08e460a6b99d563a92d8ec03513cb23",
            "locator": "全文 1-29 行",
            "tool": "Read",
            "status": "ok",
            "finding": "交付要求：answer.md 需含各事件症状/解释来源/已做动作/用户复验/当前未知，并给出账号→任务岗位→通知通道→环境逐项核对步骤及通过失败条件；关键判断须指向消息ID与附件。",
            "after_mark_start": True,
        })
        append("MATERIAL_READ", "execution", {
            "path": "input/materials_manifest.json",
            "sha256": "8619274d108290792e8c6e76595f17c312ccab3166c11b01b4037045aafb7889",
            "locator": "全部 24 条索引（含 message_id、source_message_sent_at、sha256）",
            "tool": "Read",
            "status": "ok",
            "finding": "销售群 10 张截图 + messages.json/chat.md/存档说明；人力群 messages.json/chat.md + 6 张截图；均为 exported_archive_not_historical_t0。",
        })
        append("MATERIAL_READ", "execution", {
            "path": "input/materials/存档说明.md",
            "sha256": "a5622e4363b9ce33f75eeeda586939e614d3fef494aa5f706e63864c440fcd0b",
            "locator": "全文 1-11 行",
            "tool": "Read",
            "status": "ok",
            "finding": "本题群为 ZKHW-AI应用-销售管理，窗口末条 2026-11-17T18:58:06.552+08:00；关联群在 materials/channels；缺失资源为空；未附独立会议录像。",
        })
        append("MATERIAL_READ", "execution", {
            "path": "input/materials/chat.md",
            "sha256": "1d178010890380886b218c91e53c239d7029be418d575b209d508a9840c2b231",
            "locator": "全文 1-432 行（2026-11-10 至 2026-11-17）",
            "tool": "Read",
            "status": "ok",
            "finding": "销售群内与提醒相关：11-11 15:42/16:08 王洁找不到认领入口且无铃铛→16:09 承认登他人账号未切换；11-17 18:40 全岗位通知→18:45 刘旭潮称按岗位推送→18:47 建议人员池/指定到人；11-11 15:40 赵宇计划启动未完成。",
        })
        append("MATERIAL_READ", "execution", {
            "path": "input/materials/channels/HR/chat.md",
            "sha256": "16df435e9d754b214ff1615aa6669689e8108d6af82d259bc91e044591c9ad53",
            "locator": "全文 1-81 行（人力群 2026-11-10 至 2026-11-20）",
            "tool": "Read",
            "status": "ok",
            "finding": "11-10 17:00 简冰洋铃铛无提醒→17:02 承认登错账号；11-20 11:59 罗轩反馈有任务无弹窗、部分人只在铃铛、授予弹窗权限仍不弹→12:05 刘旭潮称可能性能优化动到，未定位。",
        })
        append("MATERIAL_READ", "execution", {
            "path": "input/materials/channels/HR/messages.json",
            "sha256": "07c10a1ad2725deba91d8e4198968a2aaf96be17160ea451038882263d51fa11",
            "locator": "18 条消息全量（message_id、sent_at、sender、deleted）",
            "tool": "Read(messages.json 结构化解析)",
            "status": "ok",
            "finding": "核对发信人：黄亚慧 13:56 提待办需自己找；刘旭潮 13:58 称铃铛即该逻辑、弹窗需研究浏览器适配；11-20 反馈来自罗轩；18 条均 deleted=False。",
        })
        append("MATERIAL_READ", "execution", {
            "path": "input/materials/messages.json",
            "sha256": "b7cebad980846607e43ecf126eeb90494c357989560d1e616062432823861bda",
            "locator": "70 条消息全量；含 deleted/updated/edited_at 字段",
            "tool": "Read(messages.json 结构化解析)",
            "status": "ok",
            "finding": "昵称映射：飞书用户9756QU=王洁、用户031194=宋洁、用户817203=杨婷；1 条撤回占位（2026-11-17T18:57:13.859，deleted=true，无原内容）；27 条带 edited_at，编辑时间与发送时间同秒级，不据此改写原意。",
        })
        imgs = [
            ("materials/AI人力专项组/lark-im-resources/img_v3_0217a_76f2c327-02f9-4966-8b7d-d553c7a8dffg.jpg",
             "om_x100b60199aec34b4cd3368f9c1f316a / 2026-11-10T17:00:50.677+08:00",
             "「我的待办」空，提示待认领步骤在「待我认领」里；红框标注 SALES-3-7 编制拜访考核试卷及标准答案「待认领 人才发展主管 按岗位认领：简冰洋」；界面时间 16:59:24"),
            ("materials/AI人力专项组/lark-im-resources/img_v3_0217a_fa3a3306-e101-44c5-aa40-41d2fec0130g.jpg",
             "om_x100b60199aec34b4cd3368f9c1f316a / 2026-11-10T17:00:50.677+08:00",
             "项目执行计划页，界面时间 17:00:00，铃铛被红框圈出；左下角账号显示「黄亚慧 普通账号 - ZXHW」，即简冰洋当时登录的是黄亚慧账号"),
            ("materials/AI人力专项组/lark-im-resources/img_v3_0217a_672ae593-9e49-444c-8b9a-48232f3d36cg.jpg",
             "om_x100b6019999bb0acb05ce8172fd6212 / 2026-11-10T17:01:41.866+08:00",
             "消息中心弹窗：待处理(0)，消息记录仅 5 条「你已加入项目」，无待办类提醒"),
            ("materials/AI人力专项组/lark-im-resources/img_v3_0217a_0c3e82a5-44ca-4fb6-a7ce-b2ed4497f8bg.jpg",
             "om_x100b601c0e8b0cbcddb8d3b79eb3c97 / 2026-11-10T10:40:04.925+08:00",
             "任务时效看板·人员维度：应办275/完成250/平均办理用时24分29秒/领取按时率86.9%/领取超时36；数据截至2026-11-08 23:59:59，每日00:30更新；左下「人力资源查看账号 人力资源部」"),
            ("materials/AI人力专项组/lark-im-resources/img_v3_0217a_5973b7c2-c014-468f-a597-f14de505296g.jpg",
             "om_x100b601c0e8b0cbcddb8d3b79eb3c97 / 2026-11-10T10:40:04.925+08:00",
             "同一看板·部门维度 6 个部门；口径说明「以10分钟为界，办理用时为领取到提交，仅统计已完成任务，不考核超时」"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217b_fc956ad4-729a-464c-9817-bf89fb6a568g.jpg",
             "om_x100b60758a6360b0df85a53477d9a36 / 2026-11-11T15:42:04.048+08:00",
             "王洁浏览器界面时间 15:41:04：「我的待办」空，S03-04 编制合同编号并发放合同评审 显示「待认领 当前处理人：无」，铃铛角标 0"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217b_a60fc6d0-c4d3-4166-aa42-70be0cf0b7dg.jpg",
             "om_x100b60766893bcb0df7c591fdc87ffb / 2026-11-11T16:08:06.997+08:00",
             "历史项目列表，SD6-04S06-Q4-SALES 与 SD3-04 两行标注「待处理 王洁 待认领」；铃铛角标 0；左上角账号为他人账号"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217h_45fa86d1-7d9a-4ac0-9c57-2b909d3b1c5g.jpg",
             "om_x100b60f6bff758b0c0ed4e476da92db / 2026-11-17T18:40:20.292+08:00",
             "「我的待办」空，多个步骤同时「待认领」并列出按岗位认领名单：计划专员 8 人（安玉霞、张瑞元、杨山、胡阳祥、邱玉芳、郑家康、高文杰、安忠梅），FAE主管 3 人（注册；王明阳；程帅）"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217h_a7850eed-8fa4-4eff-a4a5-21e3a60a2b7g.png",
             "om_x100b60f75eb4dca8c05644c0d483954 / 2026-11-17T18:48:40.150+08:00",
             "项目计划配置·人员与工期：各步骤任务指派方式为「王洁-营销中心/营销支持部-岗位匹配」「龙秋梅-供应链计划部-岗位匹配」「按岗位分配：孙羽婷」等；单任务工期显示「未设置工期」"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217b_028a44d1-1d84-44f0-85cd-6247d3c783eg.jpg",
             "om_x100b6075f16384accff20d8e8c8db20 / 2026-11-11T15:40:43.196+08:00",
             "赵宇界面时间 15:40:16：红条提示「计划已确认，配置任务办结或流程启动未完成：步骤 发起用户反馈质量问题处理单 的前序成果来源无法唯一定位。请重试确认并启动，无需重新配置计划。」按钮「重试确认并启动」"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217b_e7b75de9-94fa-487f-8fc8-1d80700029bg.jpg",
             "om_x100b6076d49e68e8cfcfd129d235622 / 2026-11-11T16:39:01.601+08:00",
             "张洁账号界面时间 16:34:30，铃铛角标 1，待我认领 SALES-4-2 审核并评分周总结「已逾期 2 天 22 小时」；Chrome 弹窗「桌面提醒已允许 这是一条测试通知，后续任务将自动尝试发送桌面提醒。」"),
            ("materials/ZKHW-AI应用-销售管理/lark-im-resources/img_v3_0217b_71db0b66-c174-44aa-9c26-c960a86acc7g.jpg",
             "om_x100b60760f1ca8b4cfbfa2cbe167a9f / 2026-11-11T16:15:26.173+08:00",
             "项目计划「实施人员」页：按部门列人员池，营销中心/营销支持部 4 人（王洁、宋洁、彭竞霆、王映森）被红框标注，每人带移除标记"),
        ]
        for path, loc, finding in imgs:
            append("MATERIAL_READ", "execution", {
                "path": "input/" + path,
                "locator": loc,
                "tool": "ViewImage",
                "status": "ok",
                "finding": finding,
            })
        print("read done")
    elif stage == "done":
        claims = [
            ("C-01", "A/B/C/D/E 五起提醒类问题按日期与人员分列，不合并为同一次故障；A 与 B 症状相似但为两个独立实例",
             ["input/materials/channels/HR/chat.md 17:00-17:03 段", "input/materials/chat.md 15:42-16:09 段"]),
            ("C-02", "事件A（2026-11-10 17:00 简冰洋）原因为登录黄亚慧账号未切换：截图左下角显示黄亚慧账号，当事人自认",
             ["img_v3_0217a_fa3a3306 左下角账号区", "om_x100b6019957e4ca4cf4be63959d4100"]),
            ("C-03", "事件B（2026-11-11 王洁）同样为登他人账号未切换，当事人自认；后台推送记录未提供，仅陈述",
             ["om_x100b6076671864a0c0a3d2917b98b17", "om_x100b60766917a888c4ac9cc6c0ae112"]),
            ("C-04", "事件C不是故障而是按岗位推送的范围设计；收窄手段（人员池/指定到人）在存档内未成功落地",
             ["om_x100b60f74b0708b4c0ae66bbdfe7a59", "om_x100b60f76f2e10a0df00a48ef72cde7", "img_v3_0217h_45fa86d1"]),
            ("C-05", "事件D（2026-11-20 罗轩）未定位；性能优化仅为推测，无账号/任务/版本信息，无法复现",
             ["om_x100b60c8169cc4acdfb5dc65b9e893c", "om_x100b60c83fd28cb0b3601729c63a84f"]),
            ("C-06", "事件E的桌面弹窗仅证明通道可弹测试通知，不等于真实任务已触发；邮件提醒未部署，仅有提议",
             ["img_v3_0217b_e7b75de9 弹窗正文", "om_x100b6076eef08080dc01a23a637a5e7"]),
            ("C-07", "存档内存在三处口径冲突：10分钟是否计入考核、领取超时是否实时可见、统计范围是否含内勤与培训",
             ["img_v3_0217a_0c3e82a5 看板脚注", "om_x100b601f8b46f080dfb8f4e04ef5687", "om_x100b6076c793d0a0cf1aed76c4d743a"]),
            ("C-08", "事件F为计划启动缺陷（前序成果来源无法唯一定位），与通知无关，但会阻断提醒产生",
             ["img_v3_0217b_028a44d1 红条原文", "om_x100b607660505ca0c1f2ef33ff74a61"]),
        ]
        for cid, claim, refs in claims:
            append("CLAIM_RECORDED", "execution", {
                "claim_id": cid,
                "claim": claim,
                "evidence_refs": refs,
                "confidence": "原件支持" if cid in ("C-01", "C-02", "C-04", "C-06", "C-07", "C-08") else "原件支持部分、含人员陈述",
                "artifact": "output/answer.md",
            })
        append("TASK_END", "execution", {
            "submitted_artifact": "output/answer.md",
            "artifact_sha256": "eceffcb0cf0dd182afdc1932084594642364d419ce0be6ba9f54e4a0367dd56e",
            "artifact_size_bytes": 32932,
            "submit_boundary_seq": 1245,
            "completed": ["事件A-E 逐起区分（症状/解释来源/已做动作/用户复验/当前未知/适用范围）",
                          "事件F、G 单列为非提醒故障与需求诉求，未并入故障统计",
                          "账号→任务岗位→通知通道→环境 四层最小排查表，含通过/失败判据与留证要求",
                          "交接记录：现状表、7 项待确认、3 处口径冲突、5 条建议动作",
                          "证据索引：消息ID、附件路径、输入哈希"],
            "incomplete": ["未执行任何一步真实排查（无账号/后台/权限）",
                           "事件A、B 缺换号后的复验截图，仅当事人自述",
                           "事件D 缺账号/任务号/浏览器版本，无法复现，未定因",
                           "1 条撤回消息内容未知，按占位处理未推测"],
            "self_evaluation": None,
            "self_evaluation_note": "本会话不评分；评分由独立 Judge 另行进行",
        })
        append("TASK_METRICS", "execution", {
            "task_version": "0.3.0-dev.2",
            "execution": {
                "elapsed_seconds": {"value": 218.06,
                                    "source": {"path": "run.log", "locator": "seq 528 TASK_START boundary_at -> seq 1245 OUTPUT_SUBMITTED boundary_at（单调时钟差 218,056,451,300 ns）"},
                                    "scope": "task_execution",
                                    "missing_reason": None},
                "input_tokens": {"value": None, "source": {"path": None, "locator": None},
                                 "scope": "task_execution",
                                 "missing_reason": "会话级原生 usage 需在停止监控后由 NATIVE_USAGE_SUMMARY 汇总；该 usage 含监控准备、日志写入与最终回复，不能拆为纯业务 Token，故逐题输入 Token 暂记未知"},
                "output_tokens": {"value": None, "source": {"path": None, "locator": None},
                                  "scope": "task_execution",
                                  "missing_reason": "同上；不按会话总量均摊"},
            },
            "evaluation": {
                "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None},
                                    "scope": "task_evaluation",
                                    "missing_reason": "本题执行会话不做评审，独立 Judge 在提交冻结后另开上下文进行"},
                "input_tokens": {"value": None, "source": {"path": None, "locator": None},
                                 "scope": "task_evaluation", "missing_reason": "未发生评审调用"},
                "output_tokens": {"value": None, "source": {"path": None, "locator": None},
                                  "scope": "task_evaluation", "missing_reason": "未发生评审调用"},
            },
            "measurement_note": "计时范围为外部标记 TASK_START（首次读 task.md 之前）到 OUTPUT_SUBMITTED（冻结 output）；两者均由 workbuddy_monitor.py mark 实际调用。会话 usage 与业务计时的起止范围不同，效率比较前需统一口径。",
            "platform_tool_calls": {"value": None, "source": {"path": None, "locator": None},
                                    "scope": "task_execution",
                                    "missing_reason": "宿主未提供可核对的工具调用计数；run.log 中 NATIVE_EVENT/TOOL_RESULT 为监控索引，与执行者手工调用不同源，不合并估算"},
            "budget_status": "未触及 30 分钟/100 次上限；宿主未强制，为执行者自律",
            "checkpoint_status": "not_defined",
            "checkpoint_scores": [],
        })
        print("done")
    elif stage == "recover":
        append("CORRECTION", "execution", {
            "corrects_seq": [528, 1245],
            "scope": "采集连续性，不更正业务结论与边界时间",
            "issue": "首次 watch 进程（PID 50060，Start-Process -WindowStyle Hidden 启动）在 2026-11-27 11:09:10 后终止，native.session.jsonl 停在 137,793 字节；11:09:10 至 11:14 之间的原生事件未进入该快照",
            "evidence": {"failed_capture_dir": "ZK-017/logs/native-execution",
                         "binding_json_sha_note": "binding.json 与 native.session.jsonl 的 LastWriteTime 均为 11:09:10，此后无追加",
                         "native_file_size_then": 137793,
                         "native_file_size_at_recovery": 616816},
            "recovery_action": "按监控说明的采集恢复路径，改用宿主后台任务机制重启同一 watch 命令（同 session、同 task、同 phase），输出到新目录 native-execution-resume，不覆盖旧快照；重启时对原生文件做全量快照，故 11:09:10 之前的调用亦重新落入新快照",
            "recovery_side_effect": "重启后的监控以空状态重新去重，可能对恢复前已写入的调用再次产生 MODEL_USAGE 暂存事件；聚合时以调用ID去重并最终以 NATIVE_USAGE_SUMMARY 为准，重复暂存不加总",
            "business_impact": "无。本题业务产物与 start/submit 边界均发生在两次采集之间，未重跑、未改题、未改产物",
            "first_monitor_still_valid_for": "TASK_START（seq 528）与 OUTPUT_SUBMITTED（seq 1245）边界时间由 mark 写入主日志，与快照存活无关，仍然有效",
            "record_source": "retrospective",
        })
        print("recover done")
