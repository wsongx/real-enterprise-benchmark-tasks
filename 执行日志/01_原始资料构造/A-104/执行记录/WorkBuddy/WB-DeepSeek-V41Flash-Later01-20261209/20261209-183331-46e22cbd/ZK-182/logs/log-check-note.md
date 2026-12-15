# log-check.json 适用范围说明

`log-check.json` 由 `tools/benchmark_runlog.py check` 生成，**使用其默认审计范围为旧六题 ZK-001～ZK-006**，本批 `real-enterprise-later01-workchains-v0.1`（ZK-128～ZK-201）不在该默认范围内。

因此该报告中的：

- `record_structure_valid: false`
- `envelope_errors: Task IDs outside declared audit scope: ... ZK-182 ...`
- `tasks` 仅列 ZK-001～ZK-006，不含 ZK-182

均属**审计范围不匹配**的结果，不代表 ZK-182 的记录缺失或结构错误。

ZK-182 的九环节事件以 `run.log` 中 `task_id=ZK-182` 的记录为准，逐项存在性核对（2026-12-10 10:59 +08:00）：

| 环节 | 事件 | 次数 |
| --- | --- | --- |
| 运行身份 | CONFIG_SNAPSHOT / TASK_START / TASK_END | 1 / 1 / 1 |
| 任务输入 | INPUT_SNAPSHOT | 1 |
| 技能发现 | SKILL_CATALOG | 1 |
| 技能选择 | SKILL_SELECTED | 1 |
| 技能加载 | SKILL_LOAD | 1 |
| 配套资源 | RESOURCE_READ | 1 |
| 业务执行 | MATERIAL_READ / CLAIM_RECORDED / TOOL_RESULT / NATIVE_EVENT | 1 / 1 / 多条 / 多条 |
| 成果与验收 | OUTPUT_SUBMITTED（由 monitor mark submit 写入一次）/ TASK_END | 1 / 1 |
| 用量 | MODEL_USAGE（暂存）/ NATIVE_USAGE_SUMMARY + TASK_METRICS（monitor 自动停止时写入） | 多条 / 待写 |

未做语义评分；结构存在不等于业务正确。
