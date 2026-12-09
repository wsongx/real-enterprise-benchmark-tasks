# ZK-149 只有外观的客户投诉不能直接交组长

你是质量交接人。同事要求把这起投诉交给审理小组组长。材料在 `materials/`。文件是历史程序；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系库房或客户。

客户投诉如果只是外观不合格，办法把它列为轻度。严重不合格里的客户投诉要有批次性。组长审严重，组员处理轻度。没有批次性或其他严重条款时，不能因为“是客户投诉”就升级。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `grade` | `minor`、`major`、`unknown` |
| `reviewer` | `member`、`leader`、`unknown` |
| `send_to_leader` | `true`、`false` |
| `batch_stated` | `true`、`false` |

`batch_stated` 表示材料有没有把这起投诉写成批次性。没有时用 `false`。
