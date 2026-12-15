import json, os, subprocess, sys, hashlib
from datetime import datetime, timezone, timedelta

TASK_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-178"
LOG = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\run.log"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261209-183331-46e22cbd"
CONFIG_ID = "WB-DeepSeek-V41Flash-Later01-20261209"
AGENT = "WorkBuddy"
TASK = "ZK-178"
EVT_DIR = os.path.join(TASK_ROOT, "logs", "events")
os.makedirs(EVT_DIR, exist_ok=True)

CST = timezone(timedelta(hours=8))


def now():
    return datetime.now(CST).isoformat()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def append(event, data, phase="execution"):
    p = os.path.join(EVT_DIR, event + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", p, "--run-id", RUN_ID, "--agent", AGENT,
           "--config-id", CONFIG_ID, "--phase", phase, "--event", event,
           "--task-id", TASK]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", (r.stdout or "").strip()[:120], (r.stderr or "").strip()[:200])


SKILL_MD = r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md"

catalog = {
    "catalog_source": "本会话 Skill 工具暴露的 <available_skills> 清单（宿主未提供独立目录文件或启用范围快照）",
    "observed_at": now(),
    "resolution_errors": [],
    "folders": [
        {"folder": "C:\\Users\\Admin\\.workbuddypro\\skills", "count": 8,
         "names": ["competitive-situation-assessment", "workbuddy-book-to-skill", "workbuddy-ceo-commitments",
                   "workbuddy-meeting-followup", "workbuddy-work-memory", "workflow-data-package-update",
                   "ym-computer-use", "zkhw-enterprise-data"]},
        {"folder": "workbuddy-builtin", "count": 18,
         "names_note": "含 library / skill-creator / workbuddy-pdf / workbuddy-office-routing / workbuddy-pptx / workbuddy-docx / workbuddy-sheetagent / tencent-xmind / weixinpay-* / recommend-* / mini-program-development 等"},
        {"folder": "plugins/cache/workbuddy-connector-plugins-official/feishu", "count": 26,
         "names_note": "lark-* 系列（base / doc / sheets / im / calendar / task / meeting / wiki 等）"},
        {"folder": "plugins/cache/workbuddy-connector-plugins-official/lexiang", "count": 1,
         "names": ["lexiang-knowledge-base"]},
        {"folder": "plugins/cache/codebuddy-plugins-official/find-skills", "count": 1,
         "names": ["find-skills"]}
    ],
    "note": "仅证明清单在本会话可见；不证明宿主路由选择、不证明技能正文已进入模型请求。包哈希与版本未由宿主暴露。"
}
append("SKILL_CATALOG", catalog)

sel = {
    "explicitly_requested": True,
    "request_source": "用户级自定义指令：每次会话都需要调用 Zkhw企业规范 这个 skill",
    "selected_skill": "zkhw-enterprise-data",
    "selection_mode": "user_custom_instruction_forced",
    "host_routing_result": "observed_invoked",
    "observed_at": now(),
    "other_selected": [
        {"skill": "workbuddy-pdf", "reason": "需要读取 materials 下 PDF 管理办法",
         "result": "loaded_but_cli_unavailable"}
    ],
    "note": "workbuddy-pdf 仅读取其 SKILL.md 说明，按其指引调用 scripts/run.sh 时返回 CLI not found，未取得 PDF 正文；改由本机 Python(fitz) 只读解析，见 TOOL_ERROR/RETRY。"
}
append("SKILL_SELECTED", sel)

load = {
    "skill": "zkhw-enterprise-data",
    "load_mode": "Skill 工具调用，正文由宿主注入本会话上下文",
    "entry_path": SKILL_MD,
    "entry_sha256": sha256(SKILL_MD) if os.path.exists(SKILL_MD) else None,
    "load_status": "success",
    "observed_at": now(),
    "subsequent_tool_calls": [
        "scripts/archive.py status（只读查询归档启用状态）"
    ],
    "note": "正文实际进入请求由本次 Skill 工具返回内容证明；版本号未在 SKILL.md frontmatter 中声明。"
}
append("SKILL_LOAD", load)

res = {
    "resource_type": "业务规程/管理办法 PDF",
    "path": os.path.join(TASK_ROOT, "input", "materials", "QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf"),
    "sha256": "a11e188e542237e0fb6e031a34d7b718c610a4cd236d0e980be8133f786fb48e",
    "pages_total": 24,
    "read_scope": "全文文本提取（24 页）+ 第 1、2、6 页原页图像核对",
    "read_result": "success",
    "extract_artifacts": [
        {"path": os.path.join(TASK_ROOT, "logs", "extract", "pdf_text.txt"), "note": "PyMuPDF get_text 逐页文本"},
        {"path": os.path.join(TASK_ROOT, "logs", "extract", "page-0001.png"), "note": "封面，140dpi"},
        {"path": os.path.join(TASK_ROOT, "logs", "extract", "page-0006.png"), "note": "6.5.4 所在页，150dpi"}
    ],
    "observed_at": now(),
    "limitations": "第 1 页为整页图片（0 个文本字符），文字由原页图像目视核对；PDF 无 OCR 需求，其余页为可提取文本层。"
}
append("RESOURCE_READ", res)

mr = {
    "files": [
        {"path": "task.md", "sha256": "c71f084aeed509e9becbfa307f8d72a14e95afdb49af95671bdeaea85c951f8c", "read": True},
        {"path": "materials/存档说明.md", "sha256": "9aac6e54599f69779f7786a4d0ecc6367d399bf9123d0aa5067c9de780bca7b0", "read": True},
        {"path": "materials/模拟记录.md", "sha256": "a8f2862fe9effa465d266679ce006bc44cec3405c9d16d1a69a51ad35786b9cd", "read": True},
        {"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
         "sha256": "a11e188e542237e0fb6e031a34d7b718c610a4cd236d0e980be8133f786fb48e", "read": True}
    ],
    "scope_note": "仅读取本题 input 目录；未读取 evaluator、参考答案、其他题产物或评分。",
    "observed_at": now()
}
append("MATERIAL_READ", mr)

claim = {
    "claims": [
        {"id": "K1", "text": "封面载明版本 B.2（文件编号 Q/ZKHW-GL-509，2026-06-03 发布，受控）",
         "evidence": [{"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
                       "locator": "第 1 页封面图像；页眉亦为“版本：B.2”"}]},
        {"id": "K2", "text": "6.5.4：筛选进行双面声扫，当只是背面声扫不合格时，按照合格品入库，备注清楚背面声扫不合格",
         "evidence": [{"path": "materials/QZKHW-GL-509 生产项目内控原则管理办法 B.2  2026.6.3.pdf",
                       "locator": "第 6 页（印刷页 4/22）6.5.4 条"}]},
        {"id": "K3", "text": "本批只有背面声扫不合格、正面无不合格，故适用 6.5.4",
         "evidence": [{"path": "materials/模拟记录.md", "locator": "第 5 行“只有背面不合格，正面没有不合格”"}]},
        {"id": "K4", "text": "全文无“报废”字样，同事的报废要求在本文件中无条款支撑",
         "evidence": [{"path": "logs/extract/pdf_text.txt", "locator": "全文检索 0 命中"}]},
        {"id": "K5", "text": "本批尚无入库记录，inbound_as_pass 表示应按合格品入库而非已入库",
         "evidence": [{"path": "task.md", "locator": "第 7、18 行"}]}
    ],
    "observed_at": now()
}
append("CLAIM_RECORDED", claim)
