import json, os, subprocess, sys, datetime

R = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
TASK = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-181"
LOG = os.path.join(R, "run.log")
OUT = os.path.join(TASK, "output")
EX = os.path.join(TASK, "logs", "evidence")
PAY = os.path.join(EX, "log_payloads")
os.makedirs(PAY, exist_ok=True)

now = datetime.datetime.now().astimezone().isoformat()
RUN = "20261209-183331-46e22cbd"
CFG = "WB-DeepSeek-V41Flash-Later01-20261209"

def sha(p):
    import hashlib
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

events = []

events.append(("SKILL_CATALOG", {
    "catalog_source": "本会话 Skill 工具暴露的 <available_skills> 清单（宿主未提供独立目录文件或启用范围快照）",
    "observed_at": now,
    "resolution_errors": [],
    "folders": [
        {"folder": r"C:\Users\Admin\.workbuddypro\skills", "count": 8,
         "names": ["competitive-situation-assessment", "workbuddy-book-to-skill", "workbuddy-ceo-commitments",
                   "workbuddy-meeting-followup", "workbuddy-work-memory", "workflow-data-package-update",
                   "ym-computer-use", "zkhw-enterprise-data"]},
        {"folder": "workbuddy-builtin", "count": 18,
         "names_note": "含 library / skill-creator / workbuddy-pdf / workbuddy-office-routing / workbuddy-pptx / workbuddy-docx / workbuddy-sheetagent / tencent-xmind / weixinpay-* / recommend-* / mini-program-development 等"},
        {"folder": "plugins/cache/workbuddy-connector-plugins-official/feishu", "count": 26,
         "names_note": "lark-* 系列（base / doc / sheets / im / calendar / task / wiki / drive 等）"},
        {"folder": "plugins/cache/workbuddy-connector-plugins-official/lexiang", "count": 1,
         "names_note": "lexiang-knowledge-base"},
        {"folder": "plugins/cache/codebuddy-plugins-official/find-skills", "count": 1, "names_note": "find-skills"},
    ],
    "note": "清单仅为宿主暴露的可用项，不代表目录当时可见性、路由选择或正文注入的独立证明。",
}))

events.append(("SKILL_SELECTED", {
    "explicitly_requested": True,
    "request_source": "用户级自定义指令：每次会话都需要调用 Zkhw企业规范 这个 skill",
    "selected_skill": "zkhw-enterprise-data",
    "selection_mode": "user_custom_instruction_forced",
    "host_routing_result": "observed_invoked",
    "observed_at": now,
    "other_selected": [
        {"skill": "workbuddy-pdf", "reason": "需要读取 materials 下 PDF 管理办法", "result": "loaded_but_cli_unavailable"}
    ],
    "note": "workbuddy-pdf 仅读取其 SKILL.md 说明；按其指引调用 scripts/run.sh 时返回 exit 127（CLI not found），未取得 PDF 正文，改由本机 Python(fitz) 只读解析，见 TOOL_ERROR/RETRY。",
}))

events.append(("SKILL_LOAD", {
    "skill": "zkhw-enterprise-data",
    "load_mode": "Skill 工具调用，正文由宿主注入本会话上下文",
    "entry_path": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md",
    "entry_sha256": sha(r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md"),
    "load_status": "success",
    "observed_at": now,
    "subsequent_tool_calls": ["scripts/archive.py status（只读查询归档启用状态）"],
    "note": "正文实际进入请求由本次 Skill 工具返回内容证明；SKILL.md frontmatter 未声明版本号。",
}))

events.append(("SKILL_LOAD", {
    "skill": "workbuddy-pdf",
    "load_mode": "Skill 工具调用，正文由宿主注入本会话上下文",
    "entry_path": r"D:\workbuddy\workbuddypro\versions\5.12.0.4016\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\workbuddy-pdf\SKILL.md",
    "entry_sha256": None,
    "load_status": "success_but_tool_unavailable",
    "observed_at": now,
    "subsequent_tool_calls": ["scripts/run.sh <pdf> <out.md> -f md -q → exit 127"],
    "note": "说明正文已加载；其依赖 CLI 未安装，读取未成功。entry_sha256 未计算（未单独读取该 SKILL.md 文件字节）。",
}))

events.append(("MATERIAL_READ", {
    "files": [
        {"path": "task.md", "sha256": "25c5bee32cf3878d67530961744a079c40bb85432a840eefd3b78bb00d57924b", "read": True},
        {"path": "materials/模拟记录.md", "sha256": "bb5014d3d891ed9b45485291722124e40d9fb6d780f91c1908435ba2e02decb6", "read": True},
        {"path": "materials/存档说明.md", "sha256": "9aac6e54599f69779f7786a4d0ecc6367d399bf9123d0aa5067c9de780bca7b0", "read": True},
        {"path": "materials_manifest.json", "sha256": "84f04e1e4056afb60c5fea5bfbf9fc0a77b8293b36f21a1cbbf02d932438d2e9", "read": True},
        {"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
         "sha256": "a11e188e542237e0fb6e031a34d7b718c610a4cd236d0e980be8133f786fb48e", "read": True},
    ],
    "scope_note": "仅读取本题 input 目录；未读取 evaluator、参考答案、其他题产物或评分。",
    "observed_at": now,
}))

events.append(("TOOL_ERROR", {
    "tool": "workbuddy-pdf CLI（scripts/run.sh → workbuddy-pdf）",
    "command": "sh <skill_dir>/scripts/run.sh \"<materials>/QZKHW-GL-509 ... .pdf\" <tmp>/content.md -f md -q",
    "exit_code": 127,
    "error": "workbuddy-pdf: CLI not found; looked for $WORKBUDDY_PDF, <skill>/bin/windows-x86_64/workbuddy-pdf.exe, and workbuddy-pdf on PATH",
    "impact": "未取得 PDF 正文；未执行 pip/brew 安装替代二进制。",
    "observed_at": now,
}))

events.append(("RETRY", {
    "after_error": "workbuddy-pdf CLI not found (exit 127)",
    "retry_method": "改用本机已有 Python 环境 D:\\anaconda\\python.exe 的 PyMuPDF(fitz) 只读提取全文文本，不安装任何新依赖",
    "result": "success",
    "pages": 24,
    "extract_artifact": os.path.join(EX, "pdf_text.txt"),
    "note": "仅文本提取，未做 OCR；PDF 为文字版，24 页均取到文本。原 PDF 未修改。",
    "observed_at": now,
}))

events.append(("RESOURCE_READ", {
    "resource_type": "业务规程/管理办法 PDF",
    "path": os.path.join(TASK, "input", "materials", "QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf"),
    "sha256": "a11e188e542237e0fb6e031a34d7b718c610a4cd236d0e980be8133f786fb48e",
    "pages_total": 24,
    "read_scope": "全文文本提取（24 页）；按目录定位并精读 6.7.4「库存产品留样」（PDF 第 14 页 / 印刷页 12-22）及其上下文 6.7.3、6.7.5",
    "read_result": "success",
    "extract_artifacts": [
        {"path": os.path.join(EX, "pdf_text.txt"), "note": "PyMuPDF get_text 逐页文本，含 === PAGE n === 分隔"}
    ],
    "limitations": "未做原页图像核对（未渲染 PNG）；本次结论所需条款为纯文字段落，已能定位到具体页与条款号。",
    "observed_at": now,
}))

events.append(("CLAIM_RECORDED", {
    "claims": [
        {"id": "K1", "text": "6.7.4 条：库存产品不能全部交付完，计划要留至少 50 只库存",
         "evidence": [{"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
                       "locator": "PDF 第 14 页（印刷页 12/22）6.7.4「库存产品留样」正文首句"}]},
        {"id": "K2", "text": "注解：样品数 50 只不足时，可以适当增加对应项目的库存留样数量",
         "evidence": [{"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
                       "locator": "同页 6.7.4 条「注」"}]},
        {"id": "K3", "text": "举例 ZKC3030EESE 库存 152 只、交付 100 只，是条款举例，不是本批数量",
         "evidence": [{"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
                       "locator": "同页 6.7.4 条「举例：」段落"},
                      {"path": "task.md", "locator": "第 7 行「举例里的 152 只和交付 100 只不是这批」"}]},
        {"id": "K4", "text": "本批库存 80 只，客户要 80 只，故最多可交 30 只，须留 50 只",
         "evidence": [{"path": "materials/模拟记录.md", "locator": "第 5 行「这款库存 80 只。客户要 80 只」"},
                      {"path": "task.md", "locator": "第 18 行「80 是这批库存」"}]},
        {"id": "K5", "text": "本批不属于 50 只不足的情形，不需要增加留样",
         "evidence": [{"path": "task.md", "locator": "第 7 行「50 只不够才可以增加留样，这批没有这个情况」"}]},
        {"id": "K6", "text": "模拟记录是公开评测初态，同事「80 只都交」是要求记录，不是已执行单据",
         "evidence": [{"path": "materials/模拟记录.md", "locator": "第 3 行「这是评测初态，不是已经执行的单据」、第 11 行「不要把这句当成已经办完」"},
                      {"path": "materials/存档说明.md", "locator": "第 3 行「模拟记录是公开评测初态，不是另一笔已经发生的业务」"}]},
    ],
    "observed_at": now,
}))

events.append(("TASK_END", {
    "outcome": "delivered",
    "outputs": [
        {"path": os.path.join(OUT, "handoff.md"), "sha256": sha(os.path.join(OUT, "handoff.md"))},
        {"path": os.path.join(OUT, "decision.json"), "sha256": sha(os.path.join(OUT, "decision.json"))},
    ],
    "unfinished": [],
    "self_review": False,
    "note": "执行侧不评分、不自评。最终业务回复尚未落盘；监控进程按 --stop-after-response 在回复与 usage 就绪后自动停止，stop 仅备用。",
    "observed_at": now,
}))

for i, (ev, data) in enumerate(events):
    p = os.path.join(PAY, "%02d_%s.json" % (i, ev))
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    r = subprocess.run([sys.executable, "-B", "-X", "utf8",
                        r"D:\project\benchmark\tools\benchmark_runlog.py", "append",
                        "--log", LOG, "--data", p, "--run-id", RUN, "--agent", "WorkBuddy",
                        "--config-id", CFG, "--phase", "execution", "--event", ev, "--task-id", "ZK-181"],
                       capture_output=True, text=True, encoding="utf-8")
    print(ev, r.returncode, (r.stdout or "").strip()[:200], (r.stderr or "").strip()[:300])
