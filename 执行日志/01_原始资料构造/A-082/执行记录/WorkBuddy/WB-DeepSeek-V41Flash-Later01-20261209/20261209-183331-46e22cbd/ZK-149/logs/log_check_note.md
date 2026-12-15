# 结构自检结果说明（ZK-149）

- 命令：`python -B -X utf8 tools\benchmark_runlog.py check --log <本轮 run.log> --out <本题 logs\log_check.json>`
- 返回：`record_structure_valid = false`，`core_record_structure_valid = false`
- 直接原因（原文）：`envelope_errors: "Task IDs outside declared audit scope: ZK-128, ... ZK-149, ..."`
- 实际含义：该检查器内置的 `expected_task_ids` 仍是旧六题集 `ZK-001～ZK-006`；本批 `real-enterprise-later01-workchains-v0.1` 的题号（ZK-115～ZK-201）整体不在其声明范围内，因此被报为越界，且 `tasks[]` 只输出 ZK-001～006，不含 ZK-149。这是检查器口径限制，不是本题记录缺失。
- 本题九环节事件的直接枚举核对（同一 run.log，task_id=ZK-149）：
  CONFIG_SNAPSHOT、INPUT_SNAPSHOT、SKILL_CATALOG、SKILL_SELECTED、SKILL_LOAD×2、RESOURCE_READ、MATERIAL_READ、TASK_START、OUTPUT_SUBMITTED、TASK_END、MODEL_USAGE 均存在。
- 未决项：TASK_METRICS 与 NATIVE_USAGE_SUMMARY 由监控在最终回复落盘后自动停止时写入；本次检查时点尚未产生，属预期而非缺失。SCORE_RECORDED/CRITERION_CHECK 由独立 Judge 后续汇入，本次不自评。
