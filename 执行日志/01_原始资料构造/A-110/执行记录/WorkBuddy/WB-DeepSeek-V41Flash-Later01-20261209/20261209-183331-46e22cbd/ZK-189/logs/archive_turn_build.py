import json, os, subprocess, datetime

SK = r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范"
TR = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-189"
SID = "b3cc8433-2937-4033-9d0f-eb22e37413e0"
ACC = "local-profile:046824492a804e4fa9e8cc23e9f7d5e7"

user_text = """读取 D:\\project\\benchmark\\docs\\后期工作链批量执行说明-20261209.md，按其中 WorkBuddy 流程执行。
本会话只领取并执行一题，不扩大范围。保持当前 Deepseek-V4.1-Flash 模型和现有设置。
先从 01 类运行根领取下一题：
D:\\project\\benchmark测试\\执行\\WorkBuddy\\WB-DeepSeek-V41Flash-Later01-20261209\\20261209-183331-46e22cbd
如果明确返回 all_tasks_prepared_not_completion_verified，再从 02 类运行根领取下一题：
D:\\project\\benchmark测试\\执行\\WorkBuddy\\WB-DeepSeek-V41Flash-Later01-20261209\\20261209-183334-69f85da6
使用已登记的配置：
D:\\project\\benchmark测试\\执行\\WorkBuddy\\_configs\\config-WB-DeepSeek-V41Flash-Later01-20261209.json
通过 prepare --next 加锁领取，不自行挑题。已有目录或已有尝试的题不重领、不覆盖、不删除。两个计划都已领取完毕时停止，并报告“领取完毕不代表全部完成”。
领取成功后，确认本会话真实 session ID、请求 ID 和确切原生 JSONL，启动一个监控进程，核对 binding 和进程存活后才读题。无法确认绑定或监控异常时，停在读题前并报告；不要删除、移动、覆盖或在原附件路径重复启动监控。
首次读题或读取业务材料前 mark start；完成并冻结 output 时，通过监控器 mark submit 登记一次 OUTPUT_SUBMITTED，不再手工追加同名事件。启用最终回复与 usage 就绪后的自动停止，保留备用 stop 命令。
按九环节据实记录，并登记一次 TASK_END；不要重复运行会重复追加事件的日志脚本。只读取本题导出的 input，产物写入本题 output；不读取 evaluator、参考答案、构造样例或其他题成果，不自评，不修改任务和评分。
保留监控生成的原生 usage 摘要，说明其中包含准备和日志开销，不将其称为已剥离开销的纯业务 Token。监控停止后的后台通知如触发额外调用，作为后处理记录，不覆盖原快照，也不声称原快照覆盖后续全部调用。
最终报告：实际配置、归档编号与原题号、运行根、产物路径、run.log、原生附件目录、plan_remaining、采集异常及备用 stop 命令。未知项如实标明。"""

reply_text = open(os.path.join(TR, "logs", "final_reply.txt"), encoding="utf-8").read()

now = datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat()

msg = {
    "account_id": ACC,
    "session_id": SID,
    "session_title": "ZK-189 后期工作链批量执行（01类）",
    "messages": [
        {
            "message_id": "01a25deb-e641-7008-99c3-41a0d63a29be",
            "turn": 1,
            "role": "user",
            "occurred_at": now,
            "source": "workbuddy_context",
            "coverage": "技能可见消息，开始于本轮",
            "text_completeness": "complete_as_supplied",
            "text": user_text,
            "files": [
                {"name": "task.md", "reference": TR + r"\input\task.md", "availability": "reference_only",
                 "reason": "路径 D:\\project\\benchmark测试\\... 不在 allowed_roots（C:\\Users\\Admin\\WorkBuddyPro\\2026-12-01-16-37-57）内，未复制原件"},
                {"name": "QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf", "reference": TR + r"\input\materials\QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf",
                 "availability": "reference_only", "reason": "同上，超出 allowed_roots，未复制原件"},
                {"name": "模拟记录.md", "reference": TR + r"\input\materials\模拟记录.md", "availability": "reference_only",
                 "reason": "同上，超出 allowed_roots，未复制原件"},
                {"name": "存档说明.md", "reference": TR + r"\input\materials\存档说明.md", "availability": "reference_only",
                 "reason": "同上，超出 allowed_roots，未复制原件"}
            ],
            "notes": "消息ID取自本会话原生 JSONL 首条 user 记录 id；用户提示词按原文保存。"
        },
        {
            "message_id": "local:" + SID + ":1:assistant:1",
            "parent_message_id": "01a25deb-e641-7008-99c3-41a0d63a29be",
            "turn": 1,
            "role": "assistant",
            "occurred_at": now,
            "source": "workbuddy_context",
            "coverage": "技能可见消息，本轮最终回复",
            "text_completeness": "complete_as_supplied",
            "text": reply_text,
            "files": [
                {"name": "handoff.md", "reference": TR + r"\output\handoff.md", "direction": "output",
                 "availability": "reference_only", "reason": "输出路径超出 allowed_roots，未复制原件"},
                {"name": "decision.json", "reference": TR + r"\output\decision.json", "direction": "output",
                 "availability": "reference_only", "reason": "输出路径超出 allowed_roots，未复制原件"}
            ],
            "notes": "assistant 消息ID平台尚未暴露，使用 local: 关联ID；正文与随后发送的最终回复一致。"
        }
    ]
}

p = os.path.join(TR, "logs", "archive_turn.json")
with open(p, "w", encoding="utf-8") as f:
    json.dump(msg, f, ensure_ascii=False, indent=2)

r = subprocess.run(["python", "-B", "-X", "utf8", os.path.join(SK, "scripts", "archive.py"), "capture", "--file", p, "--sync"],
                   capture_output=True, text=True, encoding="utf-8")
print("rc", r.returncode)
print((r.stdout or "")[:3000])
print("ERR", (r.stderr or "")[:800])
