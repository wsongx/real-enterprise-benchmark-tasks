import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append_events import append

log_check = {
    "tool": r"D:\project\benchmark\tools\benchmark_runlog.py check",
    "report": "ZK-013/logs/log_check.json（尚不存在的新文件，未覆盖旧报告）",
    "tool_returned": {"record_structure_valid": False, "core_record_structure_valid": False,
                      "event_count": 406, "native_trace_completeness_verified": False,
                      "semantic_validation": "not_performed"},
    "envelope_errors": ["Task IDs outside declared audit scope: ZK-013, ZK-014, ZK-015, ZK-016, ZK-018, ZK-019, ZK-020, ZK-021, ZK-022, ZK-023, ZK-025, ZK-026, ZK-027, ZK-028, ZK-030, ZK-031, ZK-032, ZK-033, ZK-034, ZK-035, ZK-036"],
    "diagnosis": "唯一 envelope 报错是任务号超出检查工具的默认审计范围：该工具 expected_task_ids 固定为 ZK-001…ZK-006（real-enterprise-v0.1 六题口径），而本轮任务集为 real-enterprise-v0.3 的 21 题。工具不读本轮 RUN_PLAN，因此把本轮的合法任务号判为越界；这不是本题记录字段缺失。",
    "not_claimed": "不据此声称结构检查通过；工具返回 record_structure_valid=false 如实保留，未改日志迎合检查。",
    "self_verified_coverage_for_ZK-013": {
        "运行身份": "CONFIG_SNAPSHOT seq3（prepare）、TASK_START seq119、TASK_END seq130",
        "任务输入": "INPUT_SNAPSHOT seq4（prepare）、seq120（本会话补记用户任务原文与 19 项材料哈希）",
        "技能发现": "SKILL_CATALOG seq121",
        "技能选择": "SKILL_STATUS seq122（自主未选择）",
        "技能加载": "SKILL_STATUS seq122 说明未加载",
        "配套资源": "RESOURCE_READ seq123（两份执行/监控规程 + 运行日志格式）",
        "业务执行": "MATERIAL_READ seq124-127、NATIVE_EVENT/TOOL_RESULT 由监控持续追加、CLAIM_RECORDED seq129",
        "成果与验收": "OUTPUT_SUBMITTED seq128（含 artifacts 哈希与 elapsed）、TASK_END seq130",
        "用量": "MODEL_USAGE 82 条（暂存）；TASK_METRICS 待监控收尾时写入",
    },
    "open_gaps": ["TASK_METRICS 与 NATIVE_USAGE_SUMMARY 在自动停止时写入，本轮尚未生成",
                  "评审阶段（EVAL_*）由独立上下文另行进行，本题不自评"],
    "note": "结构检查通过与否不等于业务正确，也不等于原生覆盖完整；本事件只记录实际工具返回与差异原因。",
}

append("LOG_CHECK", "summary", log_check, "LOG_CHECK")
