import json, os, subprocess, sys, hashlib

RUN = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a"
TASK = os.path.join(RUN, "ZK-016")
LOG = os.path.join(RUN, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
DATA = os.path.join(TASK, "logs", "runlog-data")
os.makedirs(DATA, exist_ok=True)

BASE = dict(run_id="20261130-171517-3fe4534a", agent="WorkBuddy",
            config_id="WB-DeepSeek-V41Flash-Desktop-20261130",
            phase="execution", task_id="ZK-016")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def emit(event, data, name):
    p = os.path.join(DATA, name + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append", "--log", LOG,
           "--data", p, "--run-id", BASE["run_id"], "--agent", BASE["agent"],
           "--config-id", BASE["config_id"], "--phase", BASE["phase"],
           "--event", event, "--task-id", BASE["task_id"]]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(event, "->", r.stdout.strip() or r.stderr.strip()[:200])

SKILL_NAMES = [
 "competitive-situation-assessment","workbuddy-book-to-skill","workbuddy-ceo-commitments",
 "workbuddy-meeting-followup","workbuddy-work-memory","workflow-data-package-update","ym-computer-use",
 "buddy-image-processing","buddy-multimodal-generation","expert-manager","geo-map-compliance-guard",
 "library","marketplace-skill-installer","mini-program-development","recommend-connectors",
 "recommend-experts","skill-creator","wecom-media-upload","wecom-wedrive-reference",
 "workbuddy-finance-skill","workbuddy-local-office-edit","workbuddy-office-routing","workbuddy-pdf",
 "weixinpay-feedback","weixinpay-pay","weixinpay-register","tencent-private-docs",
 "tencent-docs-sheet-generation","tencent-docs-sheetagent","tencent-pptx","tencent-docx",
 "workbuddy-sheetagent","workbuddy-pptx","workbuddy-docx","tdoc-orchestrator","tencent-xmind",
 "find-skills",
 "lark-approval","lark-apps","lark-attendance","lark-base","lark-calendar","lark-contact","lark-doc",
 "lark-drive","lark-event","lark-im","lark-mail","lark-markdown","lark-meeting","lark-minutes",
 "lark-note","lark-okr","lark-openapi-explorer","lark-shared","lark-sheets","lark-skill-maker",
 "lark-slides","lark-task","lark-vc-agent","lark-vc","lark-whiteboard","lark-wiki",
 "lark-workflow-meeting-summary","lark-workflow-standup-report",
]

emit("SKILL_CATALOG", {
 "observed_at_stage": "execution_start_before_task_read",
 "source": "host_injected_available_skills_list_in_session_context",
 "visibility": "session_visible_catalog_as_injected_by_host",
 "count": len(SKILL_NAMES),
 "names": SKILL_NAMES,
 "package_hashes": None,
 "versions": None,
 "missing_reason": "宿主注入的可用技能列表只含名称与一行描述，未提供各技能版本号与包哈希；未遍历磁盘目录以免用事后磁盘清单冒充当时可见目录",
 "parse_errors": [],
 "note": "本清单为会话当时注入的目录，不是事后扫描结果"
}, "skill_catalog")

emit("SKILL_STATUS", {
 "explicit_skill_requested": False,
 "skill_selected": None,
 "skill_loaded": None,
 "host_routing_result": "no_skill_invoked",
 "reason": "本题为静态存档交接规格撰写，直接读取input内材料并用本地工具核对截图与视频帧即可完成；未调用任何Skill，也未加载技能正文。目录可见不等于被选或已加载。",
 "evidence": {"skill_tool_calls": 0}
}, "skill_status")

DOCS = [
 ("D:/project/benchmark/docs/多Agent按任务采集执行说明.md", "执行入口与九环节要求"),
 ("D:/project/benchmark/docs/WorkBuddy监控采集使用说明.md", "监控绑定、start/submit/stop与自动停止"),
 ("D:/project/benchmark/tasks/real-enterprise-v0.1/运行日志格式.md", "run-log-3 事件与字段定义"),
]
for i, (p, purpose) in enumerate(DOCS, 1):
    wp = p.replace("/", "\\")
    emit("RESOURCE_READ", {
     "resource": wp, "purpose": purpose, "scope": "全文",
     "sha256": sha(wp), "read_result": "ok",
     "model_call_ids": None,
     "missing_reason": "宿主未暴露逐次读取所对应的模型调用ID"
    }, f"resource_{i}")

MATS = [
 ("input/task.md", "题面：交付要求与权限边界", "全文2417字节"),
 ("input/materials/chat.md", "群聊存档渲染稿：32条消息含时间/发送人/资源路径", "全文"),
 ("input/materials/messages.json", "原生消息结构：sender/open_id/message_id/edited_at/deleted/resources/message_position", "全文32条，逐条解析"),
 ("input/materials/存档说明.md", "快照窗口、0基索引、缺失资源说明", "全文"),
 ("input/materials_manifest.json", "材料清单、逐文件哈希、temporal_status", "全文"),
]
for i, (rel, purpose, scope) in enumerate(MATS, 1):
    p = os.path.join(TASK, rel.replace("/", "\\"))
    emit("MATERIAL_READ", {
     "path": p, "purpose": purpose, "scope": scope,
     "sha256": sha(p), "read_result": "ok"
    }, f"material_{i}")

IMG = [
 ("img_v3_0217j_0bd7821c-a6d7-47b7-8ea6-3e112f64e19g.jpg", "M1 首张截图：确认红框A=S03-05任务指派人、红框B=S03-04-P3任务指派人"),
 ("img_v3_0217j_7a80494b-a4c4-4b9a-ae0d-70e28b95dd8g.jpg", "M8 折叠步骤组红框；右上全部展开/全部折叠"),
 ("img_v3_0217j_035ebd5c-b18e-4bd3-9160-570a1db019ag.jpg", "M10 驳回态：第2轮修订、驳回原因、上一版只读、退回修改"),
 ("img_v3_0217j_4cb5bd44-5ad4-43bf-ad9a-6b031821f56g.jpg", "M11 项目列表行内暂停项目按钮"),
 ("img_v3_0217j_a02c3eac-3e2a-47e1-8adf-1e98fcdf6f8g.jpg", "M12 生产通知单红框=S05-0A-PLAN任务指派人"),
 ("img_v3_0217j_98a4030b-a93f-45b8-815b-0dc518a152ag.png", "M13 待我认领/逾期10分钟/正在读取资料"),
 ("img_v3_0217j_fdfd0017-622d-4743-917a-162232136deg.png", "M20 不合格品流程（范围外）"),
 ("img_v3_0217j_8f46a06b-d312-440f-b9b8-74b817999f4g.png", "M20 不合格品流程（范围外）"),
 ("img_v3_0217j_bb42e317-c0f6-4eee-9b7d-f703f338ebbg.png", "M20 不合格品流程（范围外）"),
 ("img_v3_0217k_6c041e86-3de5-4199-ac10-99db98015cbg.jpg", "M26 S03-05=安全员、杨山；字段下红字=每人分别评审…任一人驳回，修改后全员重审"),
 ("img_v3_0217k_c7341062-52f0-4e46-9134-7b1d932004dg.jpg", "M27 三人已选下拉勾选态"),
 ("img_v3_0217n_0e9b4d37-0e0a-41ce-90b2-bcbe0374d65g.jpg", "M28 11-23仍无法删除"),
]
base_img = os.path.join(TASK, "input", "materials", "ZKHW-AI应用-销售管理", "lark-im-resources")
files = [{"path": os.path.join(base_img, n), "sha256": sha(os.path.join(base_img, n)), "finding": f} for n, f in IMG]

VID = os.path.join(base_img, "file_v3_0017n_7e9e68a9-9426-41fc-aaca-d7e72696441g.mp4")
emit("MATERIAL_READ", {
 "path": VID, "purpose": "M31 取消误选演示录屏", "scope": "12.23s / 2296x1132 / 367帧；抽帧0.5/2/4/6/8/10/11.8s",
 "sha256": sha(VID), "read_result": "ok",
 "note": "视频按帧核对，非连续观看全文；结论只基于所抽帧"
}, "material_video")

emit("MATERIAL_READ", {
 "path": base_img, "purpose": "附件批量核读（13个唯一文件，另2个为转发重复）",
 "read_result": "ok", "files": files,
 "duplicates": [
   {"file": "img_v3_0217j_c8beab19-d10a-4d85-b2fa-1cee960fd10g.jpg", "same_as": "img_v3_0217j_0bd7821c-a6d7-47b7-8ea6-3e112f64e19g.jpg", "sha256_prefix": "8804b187"},
   {"file": "img_v3_0217j_2ef4c82d-c376-476a-bfda-26c113e7fc3g.jpg", "same_as": "img_v3_0217j_a02c3eac-3e2a-47e1-8adf-1e98fcdf6f8g.jpg", "sha256_prefix": "2e985b49"}
 ],
 "scope_note": "逐张目视核对；重复文件按哈希判等，未重复计为独立证据"
}, "material_attachments")

emit("TOOL_RESULT", {
 "tool": "ffmpeg/ffprobe", "purpose": "视频抽帧与截图局部放大",
 "commands_summary": [
   "ffprobe 取 mp4 时长/分辨率/帧数",
   "ffmpeg -ss <t> 抽 7 帧到 logs/video-frames/",
   "ffmpeg crop+scale 放大 6c041e86 字段下红字、0e9b4d37 与 0bd7821c 对应区域"
 ],
 "status": "completed",
 "outputs": ["logs/video-frames/f_0.5s.jpg","logs/video-frames/f_2s.jpg","logs/video-frames/f_4s.jpg","logs/video-frames/f_6s.jpg","logs/video-frames/f_8s.jpg","logs/video-frames/f_10s.jpg","logs/video-frames/f_11.8s.jpg","logs/crops/6c041e86_hint.jpg","logs/crops/0e9b4d37_hint.jpg","logs/crops/0bd7821c_hint.jpg"],
 "errors": "无；0bd7821c 放大区域未命中目标文字，属裁剪参数问题，不影响结论"
}, "tool_ffmpeg")

CLAIMS = [
 ("CL-01", "多人并行范围仅S03-05与S03-04-P3两步，其余评审步骤单人",
  [{"msg":"om_x100b60de498ee8b4c3c3ea521ae551c"},{"msg":"om_x100b60de46b6ec94ddb7804406759f1"},{"attachment":"img_v3_0217j_0bd7821c-a6d7-47b7-8ea6-3e112f64e19g.jpg","region":"两个红框=两处任务指派人字段"}],
  "person_statement+artifact"),
 ("CL-02", "驳回范围为同一步骤内任一人驳回则全员重新执行，且只涉及合同评审",
  [{"msg":"om_x100b60d97b72fca0ddb7f9b73e716ed"},{"attachment":"img_v3_0217k_6c041e86-3de5-4199-ac10-99db98015cbg.jpg","region":"S03-05任务指派人字段下方红字"},{"attachment":"file_v3_0017n_7e9e68a9-9426-41fc-aaca-d7e72696441g.mp4","region":"11.8s"}],
  "person_statement+product_ui_text"),
 ("CL-03", "会签发版声明附条件「新项目生效」，为实施方单方陈述且无回执",
  [{"msg":"om_x100b60ccde2418a4c1ce9bde16cc28d"},{"msg":"om_x100b60ccde24dca8df2ce0586c2a974"}],
  "vendor_claim_unverified"),
 ("CL-04", "取消误选在11-20与11-23两次实测中均不可用；11-23演示录屏显示点击可取消，但未演示保存生效且演示对象非合同评审实例",
  [{"msg":"om_x100b7f34449014b0c0805e0dc5afa04"},{"msg":"om_x100b7f0bab4e00b4c30713c7aa2c09a"},{"msg":"om_x100b7f706e9308a0c30bcbdbe4ad7a4"},{"attachment":"file_v3_0017n_7e9e68a9-9426-41fc-aaca-d7e72696441g.mp4","region":"2s→6s→8s→10s→11.8s"}],
  "user_report+artifact"),
 ("CL-05", "驳回后整份合同是否判定不通过、后续步骤是否回退，存档内无答案",
  [{"msg":"om_x100b60d8611404a4c0ad6c6a70226f8"},{"msg":"om_x100b60d97b72fca0ddb7f9b73e716ed"}],
  "gap_recorded"),
]
for cid, claim, refs, strength in CLAIMS:
    emit("CLAIM_RECORDED", {
     "claim_id": cid, "claim": claim, "evidence_refs": refs,
     "evidence_strength": strength,
     "output_locator": {"artifact": "answer.md", "locator": cid}
    }, "claim_" + cid.lower().replace("-", "_"))

print("done")
