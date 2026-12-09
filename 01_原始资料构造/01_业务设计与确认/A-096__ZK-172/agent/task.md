# ZK-172 两边都做不了ATE就不能立项

你是计划交接人。同事要求先立项并写数据手册。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

封面是 B.1，不以文件夹上的 A.0 为准。两边都无法完成 ATE 并提供用户能接受的数据时，不能立项。本题不用只有我司机台不够、还可以外送测试的那一支。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `version` | `B.1`、`A.0`、`unknown` |
| `start_project` | `true`、`false` |
| `both_unable` | `true`、`false` |
| `datasheet_substitutes` | `true`、`false` |

`version` 以封面为准。
