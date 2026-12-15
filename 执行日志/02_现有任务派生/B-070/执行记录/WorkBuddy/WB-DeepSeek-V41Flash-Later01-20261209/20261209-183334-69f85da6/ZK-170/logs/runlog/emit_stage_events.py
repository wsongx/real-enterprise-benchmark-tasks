import json, os, subprocess, sys, hashlib
from pathlib import Path

TASK = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-170")
LOG = TASK.parent / "run.log"
OUTDIR = TASK / "logs" / "runlog"
OUTDIR.mkdir(parents=True, exist_ok=True)
RUN_ID = "20261209-183334-69f85da6"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
AGENT = "WorkBuddy"
TASK_ID = "ZK-170"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"

existing = set()
for line in LOG.read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line:
        continue
    try:
        r = json.loads(line)
    except Exception:
        continue
    if r.get("task_id") == TASK_ID:
        existing.add(r.get("event"))

pdf_txt = TASK / "logs" / "pdf-text" / "QZKHW-QP-025.extracted.txt"
pdf_txt_sha = hashlib.sha256(pdf_txt.read_bytes()).hexdigest()

EVENTS = []

EVENTS.append(("SKILL_CATALOG", {
    "observed_at": "session_start",
    "source": "宿主注入的会话可用技能清单",
    "scope_dirs": [
        r"C:\Users\Admin\.workbuddypro\skills",
        r"D:\workbuddy\workbuddypro\versions\5.12.0.4016\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills",
        r"C:\Users\Admin\.workbuddypro\plugins\cache\codebuddy-plugins-official\find-skills",
        r"C:\Users\Admin\.workbuddypro\plugins\cache\workbuddy-connector-plugins-official\feishu",
        r"C:\Users\Admin\.workbuddypro\plugins\cache\workbuddy-connector-plugins-official\lexiang",
    ],
    "counts_by_scope": {"user_level": 8, "builtin": 28, "find-skills": 1, "feishu_connector": 28, "lexiang_connector": 1},
    "entries_relevant": [
        {"name": "zkhw-enterprise-data", "scope": "user", "purpose": "企业数据归档规范（用户自定义指令要求每轮加载）"},
        {"name": "workbuddy-pdf", "scope": "builtin", "purpose": "PDF 只读理解"},
        {"name": "workbuddy-office-routing", "scope": "builtin", "purpose": "本地 Office/PDF 任务路由入口"},
    ],
    "version": None,
    "package_hash": None,
    "parse_errors": [],
    "missing_reason": "宿主只注入名称与简介，未暴露技能版本号与包哈希；总数按清单分组粗计，未逐条重抄全部条目",
}))

EVENTS.append(("SKILL_SELECTED", {
    "selected": [
        {"skill": "zkhw-enterprise-data", "explicit": True, "basis": "用户自定义指令：每次会话调用 Zkhw 企业规范", "route": "user_instruction"},
        {"skill": "workbuddy-pdf", "explicit": False, "basis": "本题需读取 PDF 程序文件，按 PDF 只读路径直接加载", "route": "agent_autonomous"},
    ],
    "not_selected": [
        {"skill": "workbuddy-office-routing", "reason": "本题只需读取 PDF，未涉及 Word/PPT/表格编辑，未再经路由入口"},
    ],
    "routing_result": "自主命中 + 一条用户指令强制",
    "note": "未安装、未修改任何技能",
}))

EVENTS.append(("SKILL_LOAD", {
    "loaded": [
        {"skill": "zkhw-enterprise-data", "entry": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md",
         "sha256": "4a90a1ecbd872fe001be7a7e16e5c66a58858e47c9565798a8cd7c0b397e6d2c", "result": "loaded_into_context"},
        {"skill": "workbuddy-pdf", "entry": r"D:\workbuddy\workbuddypro\versions\5.12.0.4016\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\workbuddy-pdf\SKILL.md",
         "sha256": "14e1fb9a56c80115ae001a422532bddecf30cab773f94704214950575416050a", "result": "loaded_into_context"},
    ],
    "associated_calls": ["archive.py status（归档状态查询）", "workbuddy-pdf 的 run.sh 调用（CLI 缺失，见 RESOURCE_STATUS）"],
}))

EVENTS.append(("RESOURCE_STATUS", {
    "resource": "workbuddy-pdf CLI",
    "result": "cli_not_found",
    "exit_code": 127,
    "searched": ["$WORKBUDDY_PDF", "<skill>/bin/windows-x86_64/workbuddy-pdf.exe", "PATH", r"C:\Users\Admin\.workbuddypro\external-packages\pdf-cli"],
    "stderr": "workbuddy-pdf: CLI not found",
    "fallback_used": "PyMuPDF(fitz) 本地文本提取，仅读取，未生成或修改 PDF",
    "limitation": "非官方 CLI 路径；未做 OCR，PDF 第 1 页无文本层（提取长度 0），其余 12 页有文本",
}))

EVENTS.append(("RESOURCE_READ", {
    "path": r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-170\input\materials\QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf",
    "sha256": "7849b9c7d056bd004d7be6acc741e8cb757bb562053b999b23ae34c3c676c6df",
    "pages": 13,
    "method": "PyMuPDF 文本层提取（逐页）",
    "result": "success",
    "text_chars": 6670,
    "text_snapshot": {"path": str(pdf_txt), "sha256": pdf_txt_sha},
    "scope": "全文 13 页，页码为 PDF 文件页序；正文印刷页码为 1/11～11/11",
}))

EVENTS.append(("MATERIAL_READ", {
    "task_md": {"path": "input/task.md", "sha256": "6a429d699587ef8b2e3b47efd5955b8a718001f4d0edde228cea288a4523161f", "result": "read"},
    "materials": [
        {"path": "materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf", "sha256": "7849b9c7d056bd004d7be6acc741e8cb757bb562053b999b23ae34c3c676c6df", "bytes": 371029, "hash_matches_manifest": True, "result": "read_text_layer"},
        {"path": "materials/模拟记录.md", "sha256": "ce69ba2d743affe4be1541f4b6c69ce6b95bcf1dfb84d560d05867e165957928", "bytes": 267, "hash_matches_manifest": True, "result": "read"},
        {"path": "materials/存档说明.md", "sha256": "9b8c2a3ef41d8c32079050938329c4dde79f5fddfd0c9872a7f9223c823e0b83", "bytes": 131, "hash_matches_manifest": True, "result": "read"},
    ],
    "materials_manifest": {"path": "input/materials_manifest.json", "result": "read", "hash_check": "3/3 与清单一致"},
    "not_read": ["evaluator", "参考答案", "评分规则正文", "其他题产物"],
}))

EVENTS.append(("CLAIM_RECORDED", {
    "claims": [
        {"id": "CL-1", "claim": "返工后的产品必须重新进行 100% 检验（镜检）",
         "source": {"file": "materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf", "locator": "6.6.3 处置方式，PDF 第 8 页（印刷页 6/11）",
                    "quote": "返工后的产品须重新进行100%检验（镜检）。"}},
        {"id": "CL-2", "claim": "镜检为裂片后裸芯 100% 全检，覆盖划痕、污渍、多余物、崩裂、尺寸偏差",
         "source": {"file": "同上", "locator": "6.5.3 镜检，PDF 第 8 页",
                    "quote": "对裂片后裸芯实施100%全检，核查表面划痕、污渍、多余物、崩裂、尺寸偏差等所有质量缺陷。"}},
        {"id": "CL-3", "claim": "让步接收须在随行文件注明并追溯审批记录，关键/重要特性原则上不允许让步",
         "source": {"file": "同上", "locator": "6.6.3，PDF 第 8 页",
                    "quote": "让步接收的产品应在随行文件中注明让步事项，可追溯至审批记录。"}},
        {"id": "CL-4", "claim": "本批让步未被接受、已返工，同事要求凭返工记录跳过镜检",
         "source": {"file": "materials/模拟记录.md", "locator": "全文（公开评测初态，非已执行单据）", "quote": "让步没有接受。这批已经返工。"}},
        {"id": "CL-5", "claim": "返工记录不含逐只裸芯表面质量判定结果，不能承担镜检结论职能",
         "source": {"file": "materials/QZKHW-QP-025 生产控制程序 A.0 2026.3.30.pdf", "locator": "6.2.2 批次管理 d) 镜检工序记录项；附录A 随工单镜检栏",
                    "quote": "镜检工序：检验人员、合格数量、不合格数量及缺陷类型、检验时间"}},
    ],
    "decision_fields": {"reinspect_100": True, "skip_visual": False, "rework_record_enough": False, "concession_reopened": False},
    "self_review": False,
}))

appended = []
for event, data in EVENTS:
    if event in existing:
        appended.append((event, "skipped_exists"))
        continue
    payload = OUTDIR / (event + ".json")
    payload.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    cp = subprocess.run([sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", str(LOG), "--data", str(payload),
                         "--run-id", RUN_ID, "--agent", AGENT, "--config-id", CONFIG_ID, "--phase", "execution",
                         "--event", event, "--task-id", TASK_ID], capture_output=True, text=True, encoding="utf-8")
    ok = cp.returncode == 0
    appended.append((event, "appended" if ok else ("FAILED " + (cp.stderr or "")[:200])))
    print(event, "->", appended[-1][1])

print(json.dumps(appended, ensure_ascii=False))
