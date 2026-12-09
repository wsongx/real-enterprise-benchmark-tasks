# ZK-169 关键特性让步要有顾客书面同意

你是不合格品交接人。同事要求先让步接收。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

关键或重要特性原则上不允许让步接收。确需让步要有顾客书面同意。原则上不是先收再补。本题不是验证未完成时的例外放行。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `concession` | `true`、`false` |
| `principle_authorizes` | `true`、`false` |
| `written_consent` | `true`、`false` |
| `release_form_task` | `true`、`false` |

`release_form_task` 表示是否把本题当成例外放行单那一题。这里用 `false`。
