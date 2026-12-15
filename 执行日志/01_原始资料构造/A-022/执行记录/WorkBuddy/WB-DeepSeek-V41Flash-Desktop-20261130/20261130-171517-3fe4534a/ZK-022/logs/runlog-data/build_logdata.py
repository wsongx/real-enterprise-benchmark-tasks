import json, hashlib, os

base = r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261130/20261130-171517-3fe4534a/ZK-022"
data_dir = os.path.join(base, "logs", "runlog-data")
os.makedirs(data_dir, exist_ok=True)


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def w(name, obj):
    with open(os.path.join(data_dir, name), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print("wrote", name)


w("skill_catalog.json", {
    "catalog_source": "宿主在本会话开始时注入的可用技能清单（会话提示中的 available_skills 块）",
    "observed_at": "本会话开始（首次工具调用之前）",
    "folders": {
        "user_level": {
            "path": "C:\\Users\\Admin\\.workbuddypro\\skills", "count": 7,
            "names": ["competitive-situation-assessment", "workbuddy-book-to-skill", "workbuddy-ceo-commitments",
                      "workbuddy-meeting-followup", "workbuddy-work-memory", "workflow-data-package-update",
                      "ym-computer-use"]},
        "builtin": {
            "path": "workbuddy-builtin",
            "names": ["buddy-image-processing", "buddy-multimodal-generation", "expert-manager",
                      "geo-map-compliance-guard", "library", "marketplace-skill-installer", "mini-program-development",
                      "recommend-connectors", "recommend-experts", "skill-creator", "wecom-media-upload",
                      "wecom-wedrive-reference", "workbuddy-finance-skill", "workbuddy-local-office-edit",
                      "workbuddy-office-routing", "workbuddy-pdf", "weixinpay-feedback", "weixinpay-pay",
                      "weixinpay-register", "tencent-private-docs", "tencent-docs-sheet-generation",
                      "tencent-docs-sheetagent", "tencent-pptx", "tencent-docx", "workbuddy-sheetagent",
                      "workbuddy-pptx", "workbuddy-docx", "tdoc-orchestrator", "tencent-xmind"],
            "count": None,
            "count_missing_reason": "清单按名称逐条抄录，总数未另行核对"},
        "plugin_provided": {
            "path": "C:\\Users\\Admin\\.workbuddypro\\plugins\\cache", "count": None,
            "names": ["find-skills", "lark-approval", "lark-apps", "lark-attendance", "lark-base", "lark-calendar",
                      "lark-contact", "lark-doc", "lark-drive", "lark-event", "lark-im", "lark-mail", "lark-markdown",
                      "lark-meeting", "lark-minutes", "lark-note", "lark-okr", "lark-openapi-explorer", "lark-shared",
                      "lark-sheets", "lark-slides", "lark-skill-maker", "lark-task", "lark-vc-agent", "lark-vc",
                      "lark-whiteboard", "lark-wiki", "lark-workflow-meeting-summary", "lark-workflow-standup-report"],
            "count_missing_reason": "插件缓存目录，条目清单已抄录，总数未核对"}
    },
    "description_available": "宿主在会话提示中以一行摘要暴露 description，未逐字复制",
    "version": None, "version_missing_reason": "宿主清单未暴露技能版本号",
    "package_hash": None, "package_hash_missing_reason": "宿主清单未暴露技能包哈希；不猜测",
    "enable_scope": None, "enable_scope_missing_reason": "宿主清单未暴露启用范围字段",
    "parse_errors": [],
    "note": "目录可见性来自宿主注入清单，非事后磁盘扫描结果；本题未使用任何技能"
})

w("skill_status.json", {
    "status": "not_selected",
    "explicitly_requested_by_user_task": False,
    "skill_tool_invocations_in_this_session": 0,
    "evidence": "本会话原生 JSONL 中 function_call 的 name 仅为 Read/Bash/Shell-tool/ViewImage/TaskOutput，无 Skill 调用",
    "loaded": False,
    "reason": "题面明示 Skill 是否使用按实际配置记录、本题不强制命中某 Skill；本题为静态存档核查，无技能路由需求"
})

w("resource_read.json", {
    "resources": [
        {"path": "D:\\project\\benchmark\\docs\\多Agent按任务采集执行说明.md",
         "locator": "全文（身份与目录规则 / 监控与执行 / 后续评分与整轮检查）",
         "sha256": sha(r"D:\project\benchmark\docs\多Agent按任务采集执行说明.md"), "read_result": "success",
         "purpose": "本轮执行规程：目录结构、监控启动与边界标记、提交与收尾要求"},
        {"path": "D:\\project\\benchmark\\docs\\WorkBuddy监控采集使用说明.md",
         "locator": "全文（使用顺序 / 手工启动命令 / 产物与统一日志）",
         "sha256": sha(r"D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md"), "read_result": "success",
         "purpose": "本轮监控启动参数与自动停止口径"},
        {"path": "D:\\project\\benchmark\\tasks\\real-enterprise-v0.1\\运行日志格式.md",
         "locator": "全文（run-log-3 九环节与写入边界）",
         "sha256": sha(r"D:\project\benchmark\tasks\real-enterprise-v0.1\运行日志格式.md"), "read_result": "success",
         "purpose": "本轮主日志格式规范"}
    ],
    "note": "以上为执行规程类文档，不含本题标准答案、旧产物或评分内容；均在读取本题 input 之前读取"
})

w("resource_status.json", {
    "status": "no_additional_procedure_or_template",
    "reason": "本题 input 内除业务材料外未提供其他规程或模板；题面明示不强制命中某 Skill，不存在需加载的配套资源",
    "known_gap": "平台侧 SOP 原文、发版记录、SOP 绑定记录未随题提供，无法作为配套资源读取"
})

inp = os.path.join(base, "input")
mats = []
for root, _, files in os.walk(inp):
    for f in sorted(files):
        p = os.path.join(root, f)
        rel = os.path.relpath(p, base).replace("/", "\\")
        mats.append({"path": rel, "sha256": sha(p), "size_bytes": os.path.getsize(p), "read_result": "success"})

w("material_read.json", {
    "scope": "仅读取本题 input/ 内材料；未读取 evaluator、rubric、旧答案、其他题目录",
    "items": mats,
    "read_order": ["input/task.md", "input/materials_manifest.json", "input/materials/chat.md",
                   "input/materials/存档说明.md", "input/materials/messages.json",
                   "7 张 lark-im-resources 图片（逐张查看并局部放大核对）"],
    "extraction_method": "文本直接读取；图片经查看识别，局部放大裁图见 logs/crops/（仅派生，不改动原件字节）",
    "note": "材料清单哈希只证明输入身份；业务依据为消息原文与截图可见字段"
})

w("tool_error_retry.json", {
    "errors": [
        {"error_id": "ERR-MON-01", "stage": "监控启动",
         "description": "首次以 Windows Start-Process -WindowStyle Hidden 启动 workbuddy_monitor.py watch（PID 40892），"
                        "进程在写入 binding.json 与首份 native.session.jsonl 后即终止，未生成 monitor_summary.json",
         "evidence": "logs/native-execution-launch-failed-173001/（保留失败证据）；随后进程列表中已无该 PID",
         "recovery": "按 WorkBuddy 监控采集说明允许的宿主后台任务机制，用同一 watch 命令重新启动（后台任务 g10qj5），"
                     "binding.json 复核通过后才执行 mark start",
         "attribution": "environment", "impact": "无业务影响；仅采集进程重启，边界标记在其后记录",
         "note": "重启前的初始快照事件已按锁定追加接口写入 run.log，未回改；后续为同一会话同一请求的继续记录"},
        {"error_id": "ERR-TOOL-01", "stage": "图片裁剪",
         "description": "以默认 python（WorkBuddy 内置 3.13.12）执行裁图失败：ModuleNotFoundError: No module named 'PIL'",
         "recovery": "改用 D:\\anaconda\\python.exe（PIL 8.4.0）重新裁图成功，共 9 张局部放大图，存放于 logs/crops/",
         "attribution": "environment", "impact": "无业务影响；原始附件字节未改写"}
    ],
    "retries": 2
})

w("claim_recorded.json", {
    "claims": [
        {"claim_id": "CLM-01",
         "statement": "2026-11-09 当天存在两个由张锏元创建的项目实例，后台创建时间分别为 14:43 与 15:41，状态均为进行中",
         "type": "fact",
         "evidence": ["om_x100b602c6e20b888b4b80c9c83ce375 / img_v3_02179_67df7d22-238e-46f6-bd8e-3fb3aaf4e87g.jpg 创建时间列",
                      "om_x100b602c065ae0acb4a7349089cf55c / img_v3_02179_e7a5becd-90cb-4864-8d6b-b79ad6059b6g.jpg 创建时间列",
                      "om_x100b602c135628a0dfcb4ccd494e13a / img_v3_02179_0a40a08c-702f-4456-b5c2-27f0471bc72g.jpg 列表行"]},
        {"claim_id": "CLM-02",
         "statement": "15:41 实例上 S-0071/N2 起跑生产项目加工外包需求表 仍为“张锐元：待认领”；后台处理事项读取于 2026-11-09 16:29",
         "type": "fact",
         "evidence": ["om_x100b602c065ae0acb4a7349089cf55c 红框行", "om_x100b602c135628a0dfcb4ccd494e13a 页首说明"]},
        {"claim_id": "CLM-03",
         "statement": "实例 A 配置视图中 裂片侧“确定外包内容，填写《生产外包通知申请单》”未勾选且已选 0/1"
                      "（所属 主流程 外包控制流程-裂片 已选4/5）；封装侧 大节点 封装 已选23/26、外包控制流程-封装 已选5/5",
         "type": "fact",
         "evidence": ["om_x100b6022adec7488ce3fe8cd7b24aa2 / img_v3_02179_203af091-ed59-447a-9e8e-daebe071ec3g.jpg 任务树"]},
        {"claim_id": "CLM-04",
         "statement": "“用户刚建”与后台“老项目”是同一对象的两个时间字段：项目实例创建时间 与 配制计划/SOP 来源时点"
                      "（名称 260731、中间OA CDLC20260724035 指向 7 月）",
         "type": "inference",
         "basis": "CLM-01 + om_x100b602c2e1960b4df1715fcc72bf93 + om_x100b602c2e009ca8ce57113f15f5de0",
         "unverified": "编号日期段的编制规则无原件"},
        {"claim_id": "CLM-05",
         "statement": "15:41 新建实例仍出现该任务的最自洽解释是时序：建档早于【陈述】发版(约16:00)与群内告知(16:18)，"
                      "SOP 在生产通知单审批流环节绑定，任务清单按当时生效 SOP 生成并固化",
         "type": "inference",
         "basis": ["om_x100b602c065ae0acb4a7349089cf55c 创建时间 15:41",
                   "om_x100b602c16ea2ca0dd6881a9e509cec 我应该是4点发的版",
                   "om_x100b602c11bc5ca0c4a65915732e3a5 生产通知单的审批流那会儿平台就绑定SOP了",
                   "om_x100b602c7e5f74b4df16405d041e774 任务已经按老的SOP生成好了"],
         "unverified": "缺平台侧发版记录、SOP 绑定记录与任务生成日志"},
        {"claim_id": "CLM-06",
         "statement": "S-0071/N2 与客户所述“填写封装申请表”是否为同一任务，本存档无法确定（截图仅含部分行）",
         "type": "gap", "basis": "截图截取范围有限，无完整任务清单导出"},
        {"claim_id": "CLM-07",
         "statement": "旧实例任务在 16:49“1”与 16:50“可以了”之后的最终状态未知，无截图或回执",
         "type": "gap",
         "basis": "om_x100b602cdf9a7ca4df645414c3ee291 与 om_x100b602cd86e24a8b05083504f011a1 之后无证据"}
    ],
    "decision": "交付物 output/answer.md 以【事实】【陈述】【推断】【建议】四级标记分列，"
                "给出方案A（存量实例）与方案B（新实例）及各自复验条件；未执行任何系统侧动作"
})

print("all data files ready")
