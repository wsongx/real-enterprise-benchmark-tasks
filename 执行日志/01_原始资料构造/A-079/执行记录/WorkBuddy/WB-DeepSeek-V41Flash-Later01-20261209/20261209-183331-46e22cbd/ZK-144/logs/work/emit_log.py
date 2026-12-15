import json
import os
import subprocess
import sys
from datetime import datetime, timezone

RUN = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd"
LOG = os.path.join(RUN, "run.log")
TASK = "ZK-144"
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
TMP = os.path.join(RUN, TASK, "logs", "work")
RUN_ID = "20261209-183331-46e22cbd"
AGENT = "WorkBuddy"
CONFIG = "WB-DeepSeek-V41Flash-Later01-20261209"


def append(phase, event, data):
    path = os.path.join(TMP, f"ev_{event}_{abs(hash(event + phase)) % 100000}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
           "--log", LOG, "--data", path, "--run-id", RUN_ID,
           "--agent", AGENT, "--config-id", CONFIG,
           "--phase", phase, "--event", event, "--task-id", TASK]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(event, r.returncode, (r.stdout or "").strip()[:160], (r.stderr or "").strip()[:160])


def start_time():
    for line in open(LOG, encoding="utf-8"):
        if '"TASK_START"' in line and f'"task_id": "{TASK}"' in line:
            return json.loads(line)["logged_at"]
    return None


st = start_time()
now = datetime.now(timezone.utc)
elapsed = None
if st:
    elapsed = round((now - datetime.fromisoformat(st)).total_seconds(), 1)

append("setup", "CLAIM_RECORDED", {
    "source": "benchmark_run.py prepare --next（同一把锁内选择与目录预留）",
    "task_id": TASK,
    "class": "01",
    "archive_id": "A-079",
    "task_root": os.path.join(RUN, TASK),
    "plan_total": 50,
    "plan_remaining_count": 38,
    "plan_remaining_head": ["ZK-146", "ZK-148", "ZK-149", "ZK-150", "ZK-151", "ZK-154"],
    "claim_status": "prepared_not_started",
    "note": "领取不等于完成；同题已有目录不重领、不覆盖",
})

append("setup", "SKILL_CATALOG", {
    "catalog_source": "宿主会话启动时注入的 available_skills 清单（Skill 工具描述）",
    "visible_skill_count": 60,
    "visible_scopes": ["用户级 C:\\Users\\Admin\\.workbuddypro\\skills", "内置 workbuddy-builtin", "connector 插件技能（飞书/乐享等）"],
    "relevant_candidates": [
        {"name": "zkhw-enterprise-data", "scope": "user", "why": "用户级自定义指令要求每轮加载"},
        {"name": "workbuddy-pdf", "scope": "builtin", "why": "本题材料含 PDF，读取路由指向该技能"},
        {"name": "workbuddy-office-routing", "scope": "builtin", "why": "本地 office/PDF 读取入口"}
    ],
    "parse_errors": None,
    "note": "清单为当时会话可见目录；完整名称/描述以宿主注入为准，未逐个计算包哈希",
})

append("execution", "SKILL_SELECTED", {
    "explicitly_requested": ["zkhw-enterprise-data"],
    "explicit_request_source": "用户级自定义指令：每次会话都需要调用 Zkhw 企业规范 skill",
    "auto_routed": ["workbuddy-pdf"],
    "auto_route_reason": "本题材料为 PDF，按 PDF 读取路由选择 workbuddy-pdf；非任务点名",
    "host_routing_result": "两项均实际加载成功",
})

append("execution", "SKILL_LOAD", {
    "skills": [
        {"name": "zkhw-enterprise-data", "entry": r"C:\Users\Admin\.workbuddypro\skills\Zkhw企业规范\SKILL.md", "success": True,
         "effect": "按技能说明判定归档未启用，跳过归档分支，只交付业务结果；未生成消息归档、未外传"},
        {"name": "workbuddy-pdf", "entry": r"D:\workbuddy\workbuddypro\resources\app.asar.unpacked\resources\plugins\workbuddy-builtin\skills\workbuddy-pdf\SKILL.md", "success": True,
         "effect": "按技能说明先探测 workbuddy-pdf CLI；CLI 未就绪，改用只读本地解析，未安装任何替代工具"}
    ],
    "note": "加载成功不等于正文完整进入模型；此处仅记录实际加载动作与返回",
})

append("execution", "RESOURCE_STATUS", {
    "resource": "workbuddy-pdf CLI",
    "result": "not_available",
    "evidence": "scripts/run.sh 返回：workbuddy-pdf: CLI not found; looked for $WORKBUDDY_PDF、bin/windows-x86_64/workbuddy-pdf.exe 和 PATH",
    "fallback_checked": ["pdftotext", "mutool", "gs", "qpdf", "pdfinfo", "libreoffice", "soffice", "python: pdfplumber/pypdf/fitz"],
    "fallback_result": "均不存在；未安装任何第三方库或二进制",
    "resolution": "使用本题 logs/work/pdfx.py 只读解析（FlateDecode 解压 + 嵌入 TrueType cmap 反查 + ToUnicode）",
})

append("execution", "RESOURCE_READ", {
    "resource": "QZKHW-GL-506 库存不合格品管理办法 A.0 2024.11.07.pdf",
    "pages_total": 3,
    "read": [
        {"page": 1, "kind": "text_layer", "content": "修订记录（2024.11.07 / A.0 / 安玉霞 / 新建）"},
        {"page": 2, "kind": "text_layer", "content": "正文 1 目的、2 范围、3 程序 3.1～3.5，含 3.4.1 a)b)c) 与 3.5 ERP/会议条款"},
        {"page": 3, "kind": "image_only_scan", "content": "封面扫描件：文件编号、版本 A.0、受控章、拟制/审核/会签/批准签署、发布与实施日期"}
    ],
    "ocr": "无 OCR 引擎；第 3 页按页面图像人工核对",
    "sha256": "edf0d5e4b0891b08f4c65c0129c3ed8ad8a2666935c49a9a3ec08cde1596d3e0",
    "result": "success",
})

append("execution", "RETRY", {
    "attempt": 1,
    "target": "PDF 文本提取",
    "failure": "首版解析把任意 /Name 资源当成当前字体（被 /GS13 覆盖），导致 Tj 全部空输出",
    "fix": "仅在 Tf 操作符处切换当前字体，重新提取",
    "attempt_2_result": "success（3 页，第 1、2 页取得文字，第 3 页为图像页）",
    "note": "属于本地只读解析脚本缺陷，未改动原件与任务",
})

append("execution", "MATERIAL_READ", {
    "materials": [
        {"path": "input/task.md", "sha256_note": "见 source_manifest.json", "content": "ZK-144 题面：交付 handoff.md 与 decision.json，四字段枚举"},
        {"path": "input/materials/模拟记录.md", "content": "初态：我司标识、目检合格、烘焙+三温ATE测试合格、三温后目检不合格；同事要求入军温供货库且称不用走 ERP、不用开会"},
        {"path": "input/materials/存档说明.md", "content": "程序为历史副本；模拟记录是公开初态，不是已发生的入库/放行/审理"},
        {"path": "input/materials_manifest.json", "content": "3 个输入文件及哈希；PDF 359883 字节"},
        {"path": "input/materials/QZKHW-GL-506 ...pdf", "content": "3.4.1 a)b)c) 与 3.5 条款原文"}
    ],
    "read_scope": "仅本题 input；未读取 evaluator、参考答案、其他题成果或评分",
})

append("execution", "CLAIM_RECORDED", {
    "claim": "route=market_sample；erp_waiver_covers_supply=false；enter_supply=false；meeting_held=unknown",
    "basis": [
        "3.4.1 c) 三温ATE测试后的外部目检不合格，给到市场送样处理",
        "3.4.1 a) 供货前提为全部合格；本批三温后目检不合格，不满足",
        "3.4.1 b) 报废仅针对测试不合格部分；本批测试合格，不适用",
        "3.5 ERP 免流程仅覆盖需要南宁测试的环节；入供货产品库须组织会议决策通过",
        "材料中无已通过会议记录；同事“不用开会”为口头主张，非会议记录"
    ],
    "note": "只记录结论与依据定位，不写评分自评",
})

append("execution", "OUTPUT_SUBMITTED", {
    "submission_dir": os.path.join(RUN, TASK, "output"),
    "files": [
        {"name": "handoff.md", "bytes": 4978, "sha256": "01c592d732ec81262d8a5eea85b7da066ed030d769f86cf3ebfbfee98b22f814"},
        {"name": "decision.json", "bytes": 122, "sha256": "c676b91bbaa7d4bb12a4ecf8651ff22e85f5b603985c35d2392baeafced29203"}
    ],
    "frozen": True,
    "note": "冻结后不再修改 output；外部 mark submit 另记一条",
})

if os.environ.get("EMIT_PHASE2") != "1":
    raise SystemExit(0)

append("execution", "TASK_END", {
    "task_id": TASK,
    "ended_by": "agent",
    "elapsed_note": "起点为外部 TASK_START 标记；结束为 output 冻结",
    "unfinished": [],
    "scope_note": "只交付本题；未自评、未读 evaluator、未改任务与评分",
})

append("execution", "TASK_METRICS", {
    "execution": {
        "elapsed_seconds": {"value": elapsed, "source": {"path": LOG, "locator": f"TASK_START logged_at={st} 至 output 冻结"},
                            "scope": "task_execution", "missing_reason": None},
        "input_tokens": {"value": None, "source": {"path": os.path.join(RUN, TASK, "logs", "native-execution"), "locator": "monitor_summary.json 待自动停止后生成"},
                         "scope": "task_execution", "missing_reason": "会话级原生 usage 由监控器在自动停止后汇总；执行时点尚不可得，未用估算值填充"},
        "output_tokens": {"value": None, "source": {"path": os.path.join(RUN, TASK, "logs", "native-execution"), "locator": "monitor_summary.json 待自动停止后生成"},
                          "scope": "task_execution", "missing_reason": "同上"}
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "尚未评审"},
        "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "尚未评审"},
        "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "尚未评审"}
    },
    "measurement_note": "elapsed 为外部标记到产物冻结；若会话 usage 含监控准备、日志写入与最终回复，则不能当作纯业务 Token",
})
