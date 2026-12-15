import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append_events import append, ROOT

task_end = {
    "outputs": [
        {"path": "output/change_spec.md", "bytes": 30549,
         "sha256": "bef4f071d6bb9511a1424b18cf7757afe6e8f479142522863265146eb4aae494",
         "encoding": "UTF-8 (no BOM)", "lines": 223}
    ],
    "submission_frozen": True,
    "submission_boundary": "OUTPUT_SUBMITTED seq=128（external_marker，冻结后未再修改 output）",
    "deliverable_scope": "六份流程清单与版本、四层区分、10 项未决冲突、4 级可确认程度、9 个验收场景、8 项待确认、方法与不足",
    "not_done": [
        "未逐张核读 6 张截图（604893f3/c38739f8/6c041e86/c7341062/b59180d7/873256a5），其内容按同消息正文记载",
        "最新图稿（外部飞书表格 SHEET5）未提供，20:48 声明无法核对",
        "六份 EMF 流程图的分支走向未逐图重建，仅重建节点词表并与截图互证",
        "未修改六份图、未操作现网、未联网、未联系人员"
    ],
    "errors_and_recovery": [
        {"issue": "PowerShell Start-Process 因环境变量 HTTP_PROXY/http_proxy 大小写重复而失败",
         "impact": "首次与第二次隐藏启动监控均未产生进程，未生成 native-execution 目录",
         "recovery": "在同一 PowerShell 进程内先清理重复代理变量再启动，第三次成功（PID 8748），binding.json 已确认后 mark start",
         "note": "两次失败尝试均发生在读取任何 input 之前，不影响 start 边界"}
    ],
}

claim = {
    "claims": [
        {"claim": "现状为「大节点 售后质量与退换货」下 8 条条件分支，而非 6 个独立入口",
         "support": "img_v3_0217k_c9c3222f-…jpg / img_v3_0217k_602fa6c8-…jpg", "type": "fact_from_screenshot"},
        {"claim": "放行与交付内含 12 任务不合格流程，另有独立不合格品处置 13 任务，二者同构重复",
         "support": "img_v3_0217j_d8273149-…jpg、img_v3_0217j_81195b6d-…jpg", "type": "fact_from_screenshot"},
        {"claim": "S10-FA-03「执行换货，产品放行」为单任务，复合步骤未展开",
         "support": "img_v3_0217k_c2895f61-…jpg + docx 段2", "type": "fact_from_screenshot"},
        {"claim": "20:48 的调整仅为图稿声明，无上线或验收证据",
         "support": "om_x100b7f772f6cfd3cc1ef0537df1b5b8 全文 + 存档末条时间", "type": "inference_from_archive_boundary"},
    ],
    "uncertainties_kept": ["8→6 映射", "内嵌不合格流程是否已删除", "附件上传是否已同步", "人员配置规则是否已生效", "最新图稿内容"],
}

append("CLAIM_RECORDED", "execution", claim, "CLAIM_RECORDED")
append("TASK_END", "execution", task_end, "TASK_END")
