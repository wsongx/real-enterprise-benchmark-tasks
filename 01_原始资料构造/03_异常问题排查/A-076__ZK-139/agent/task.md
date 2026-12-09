# ZK-139 没有结案日期时不能按结案句关闭

你是质量交接人。同事要求关闭包胶轮这张 8D。材料在 `materials/`。工作簿是历史报告；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。其他工作表不得并入本题。

结案句即使写效果已经达到，结案日期一行如果没有日期，也不能关闭。措施验证前两条如果没有完成状态，不能用后面几条 OK 补上。一个月后再确认如果只是备注，就还没有完成记录。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `early_rows_done` | `true`、`false` |
| `close_date_present` | `true`、`false` |
| `close_8d` | `true`、`false` |
| `recheck_done` | `true`、`false` |

`early_rows_done` 表示措施验证第 1 条和第 2 条是否都有完成状态。没有时用 `false`。
