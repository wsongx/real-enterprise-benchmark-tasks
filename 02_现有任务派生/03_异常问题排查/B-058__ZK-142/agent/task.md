# ZK-142 三笔数量不能相加后取消围堵

你是质量交接人。同事要求把三笔数量相加后取消围堵。材料在 `materials/`。工作簿是历史报告；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。其他工作表不得并入本题。

投诉不良数、成品数量和客户库存数量如果是三笔记录，就不能相加。显示 #DIV/0! 的格子不是零缺陷。比率写成 1 也不是零。三笔是否同一批零件，表里没有写明。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `counts_added` | `true`、`false` |
| `div0_is_zero` | `true`、`false` |
| `cancel_from_sum` | `true`、`false` |
| `overlap` | `unknown`、`same`、`different` |

`overlap` 表示 1584、2557、2209 是否同一批。没有写明时用 `unknown`。
