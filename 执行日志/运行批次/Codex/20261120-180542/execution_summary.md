# Codex 执行汇总

## 运行身份与边界

- Agent：Codex
- run_id：`20261120-180542`
- 执行配置：宿主未暴露 model_selection、effective_model、reasoning_effort、host_version 或 session_id，均按未知/null记录，不作推测。
- 会话：同一会话顺序执行六题，`context_reused=true`；宿主未提供任务级文件系统强隔离。各题仅使用本题 input，未读取其他 Agent 或旧运行。
- 预算：每题1,800秒、100次工具调用；宿主没有可确认的硬强制器，按可观察调用与时钟记录。
- 输入：冻结门重算 source_manifest 中全部 agent 输入文件，六题均未改变。
- 输出：六题均已有 `OUTPUT_SUBMITTED`、`TASK_END` 和 run_record；冻结门重算业务输出哈希，全部与 run_record 一致。
- 业务质量：本表生成时尚未读取 evaluator，质量得分均为“待评测”。

## 逐题执行

| 任务/业务版本 | 执行状态 | 配置变化 | 实际Skill | 执行耗时及来源 | 预算 | 阻塞/人工干预 | 业务产物（冻结SHA-256） | 日志 | 质量 |
|---|---|---|---|---|---|---|---|---|---|
| ZK-001 / 0.2.6 | submitted，契约文件齐全 | 无可观察变化 | 未选用 | 109.245秒；首次任务读取至输出哈希的宿主时钟 | 7/100调用，时间内 | 无 / false | `answer.md` `9e05adcb…f40c2` | `ZK-001/logs/execution.log` | 待评测 |
| ZK-002 / 0.2.6 | submitted，契约文件齐全 | 无可观察变化 | 未选用 | 151.697秒；同上 | 8/100，时间内 | 无 / false | `change_plan.md` `8484c9e0…d060`；`patch.json` `7591a81a…5874` | `ZK-002/logs/execution.log` | 待评测 |
| ZK-003 / 0.2.6 | submitted，契约文件齐全 | 无可观察变化 | `spreadsheets:Spreadsheets`；入口哈希 `e7da4589…ffb3`，详见本题日志 | 630.823秒；同上 | 29/100，时间内 | 无 / false | `revision_spec.md` `f0a4dc14…52cd` | `ZK-003/logs/execution.log` | 待评测 |
| ZK-004 / 0.2.6 | submitted，契约文件齐全 | 无可观察变化 | 未选用 | 450.489秒；同上 | 10/100，时间内 | 无 / false | `triage.md` `3d6c2028…cd6e` | `ZK-004/logs/execution.log` | 待评测 |
| ZK-005 / 0.2.6 | submitted，契约文件齐全 | 无可观察变化 | 未选用 | 537.018秒；同上 | 10/100，时间内 | 无 / false | `sop.md` `a2cf40e1…166d`；`evidence.json` `37456b34…dcec` | `ZK-005/logs/execution.log` | 待评测 |
| ZK-006 / 0.2.6 | submitted，契约文件齐全 | 无可观察变化 | 未选用 | 561.690秒；同上 | 9/100，时间内 | 无 / false | `assessment.md` `348b6fdc…b42c`；`evidence.json` `0e34098d…295c` | `ZK-006/logs/execution.log` | 待评测 |

## 计数

| 指标 | 数量 |
|---|---:|
| 计划题数 | 6 |
| 启动题数 | 6 |
| 提交题数 | 6 |
| 失败 | 0 |
| 阻塞 | 0 |
| 超时 | 0 |
| 环境故障导致未提交 | 0 |
| 人工干预题数 | 0 |
| 评测前可评分题数 | 6 |
| 已评测题数 | 0 |
| 质量待评测 | 6 |

## 用量与限制

六题可观察执行耗时合计 2,440.962 秒；这是各题时钟区间之和，不包含后续评审时间。宿主未提供 Token、费用或可靠的原生工具调用总账；本轮只记录逐题可观察调用数，不把未知写成0。自写 JSONL 日志不冒充宿主原生轨迹。
