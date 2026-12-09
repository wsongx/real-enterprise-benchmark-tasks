# ZK-168 生产批不能套样品免工艺文件

你是验收交接人。同事要求免掉生产批的工艺文件。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

工艺文件一般情况下在鉴定批或生产批提供。样品那句不能套到这批。本题不把验证样品改成必须提供，也没有文件已经收到的记录。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `waive_file` | `true`、`false` |
| `sample_waiver_applies` | `true`、`false` |
| `lot_kind` | `verification_sample`、`production`、`unknown` |
| `file_received` | `true`、`false` |

生产批用 `production`。
