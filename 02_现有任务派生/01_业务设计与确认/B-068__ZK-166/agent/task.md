# ZK-166 已定型生产阶段不退回科研评审

你是计划交接人。同事要求退回科研封装评审。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

转入生产阶段后，按定型方案由计划直接下发作业要求和键合图。不要把科研阶段的评审再套回来。本题不改未评审科研品的规则。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `send_back` | `true`、`false` |
| `issue_by_plan` | `true`、`false` |
| `stage` | `research`、`production`、`unknown` |
| `new_review_required` | `true`、`false` |

生产阶段用 `production`。`issue_by_plan` 表示应按计划直接下发，不是已经下发。
