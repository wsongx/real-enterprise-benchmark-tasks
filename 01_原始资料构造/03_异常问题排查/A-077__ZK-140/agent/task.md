# ZK-140 改后公差无法阅读时不能按新公差放行

你是质量交接人。同事要求按整理后的新公差放行。材料在 `materials/`。工作簿是历史报告；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。其他工作表不得并入本题。

同一张表里如果既写毫米又写厘米，就不能自行选定单位。改后公差如果不是可读数值，完成情况又写进行中，申请栏的已完成不能代替这条更改。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `new_limit_readable` | `true`、`false` |
| `change_done` | `true`、`false` |
| `release_on_new_limit` | `true`、`false` |
| `unit` | `unknown`、`mm`、`cm` |

`new_limit_readable` 表示冲扁改后那一串能否直接读成公差。不能读时用 `false`。`unit` 在两种单位都出现且没有统一说明时用 `unknown`。
