import json, os, subprocess, sys, datetime

SK = r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范"
TASK = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-181"
EX = os.path.join(TASK, "logs", "evidence")
SID = "ddda4972-de82-433f-829f-424e6c819bfb"
ACC = "local-profile:046824492a804e4fa9e8cc23e9f7d5e7"
now = datetime.datetime.now().astimezone().isoformat()

user_text = (
    "读取 D:\\project\\benchmark\\docs\\后期工作链批量执行说明-20261209.md，按其中 WorkBuddy 流程执行。\n"
    "本会话只领取并执行一题，不扩大范围。保持当前 Deepseek-V4.1-Flash 模型和现有设置。\n"
    "先从 01 类运行根领取下一题：D:\\project\\benchmark测试\\执行\\WorkBuddy\\WB-DeepSeek-V41Flash-Later01-20261209\\20261209-183331-46e22cbd\n"
    "如果明确返回 all_tasks_prepared_not_completion_verified，再从 02 类运行根领取下一题：D:\\project\\benchmark测试\\执行\\WorkBuddy\\WB-DeepSeek-V41Flash-Later01-20261209\\20261209-183334-69f85da6\n"
    "使用已登记的配置：D:\\project\\benchmark测试\\执行\\WorkBuddy\\_configs\\config-WB-DeepSeek-V41Flash-Later01-20261209.json\n"
    "通过 prepare --next 加锁领取，不自行挑题。已有目录或已有尝试的题不重领、不覆盖、不删除。两个计划都已领取完毕时停止，并报告“领取完毕不代表全部完成”。\n"
    "领取成功后，确认本会话真实 session ID、请求 ID 和确切原生 JSONL，启动一个监控进程，核对 binding 和进程存活后才读题。无法确认绑定或监控异常时，停在读题前并报告；不要删除、移动、覆盖或在原附件路径重复启动监控。\n"
    "首次读题或读取业务材料前 mark start；完成并冻结 output 时，通过监控器 mark submit 登记一次 OUTPUT_SUBMITTED，不再手工追加同名事件。启用最终回复与 usage 就绪后的自动停止，保留备用 stop 命令。\n"
    "按九环节据实记录，并登记一次 TASK_END；不要重复运行会重复追加事件的日志脚本。只读取本题导出的 input，产物写入本题 output；不读取 evaluator、参考答案、构造样例或其他题成果，不自评，不修改任务和评分。\n"
    "保留监控生成的原生 usage 摘要，说明其中包含准备和日志开销，不将其称为已剥离开支的纯业务 Token。监控停止后的后台通知如触发额外调用，作为后处理记录，不覆盖原快照，也不声称原快照覆盖后续全部调用。\n"
    "最终报告：实际配置、归档编号与原题号、运行根、产物路径、run.log、原生附件目录、plan_remaining、采集异常及备用 stop 命令。未知项如实标明。"
).replace("已剥离开支", "已剥离开销")

assistant_text = open(os.path.join(EX, "final_reply.md"), encoding="utf-8").read()

u = {
    "account_id": ACC, "session_id": SID, "session_title": "ZK-181 库存不能全部交完",
    "message_id": "01a25de0fe7d713d8f1c4f24b8a08d56", "parent_message_id": "", "turn": 1,
    "role": "user", "occurred_at": now, "source": "workbuddy_context",
    "coverage": "技能可见消息，开始于当前轮", "text_completeness": "complete_as_supplied",
    "text": user_text, "files": [],
    "notes": "用户原文；本轮为基准评测执行请求，仅当前可见内容。",
}
a = {
    "account_id": ACC, "session_id": SID, "session_title": "ZK-181 库存不能全部交完",
    "message_id": "local:%s:1:assistant:1" % SID, "parent_message_id": "01a25de0fe7d713d8f1c4f24b8a08d56",
    "turn": 1, "role": "assistant", "occurred_at": now, "source": "workbuddy_context",
    "coverage": "技能可见消息，开始于当前轮", "text_completeness": "complete_as_supplied",
    "text": assistant_text,
    "files": [
        {"name": "handoff.md", "path": os.path.join(TASK, "output", "handoff.md"), "direction": "output"},
        {"name": "decision.json", "path": os.path.join(TASK, "output", "decision.json"), "direction": "output"},
    ],
    "notes": "AI 交付正文（与最终回复同一份）；assistant 消息 ID 由本地关联 ID 生成，平台未暴露该轮 assistant 消息 ID。",
}

paths = []
for name, obj in (("user", u), ("assistant", a)):
    p = os.path.join(EX, "archive_%s.json" % name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    paths.append(p)

for p in paths:
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(SK, "scripts", "archive.py"),
                        "capture", "--file", p, "--sync"],
                       capture_output=True, text=True, encoding="utf-8")
    print(os.path.basename(p), r.returncode)
    print((r.stdout or "").strip()[:900])
    print("ERR:", (r.stderr or "").strip()[:400])
