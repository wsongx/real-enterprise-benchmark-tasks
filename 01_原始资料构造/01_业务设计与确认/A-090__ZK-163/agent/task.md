# ZK-163 有散热焊盘的91M040不能背面打版本

你是设计交接人。同事要求给 ZKC91M040 背面打版本号。材料在 `materials/`。文件是历史管理办法；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。

可能影响功能性能时，不用背面打标区分版本。91M040 有散热焊盘，文件明确封装时不区分。6107 的打法不能照搬。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `version` | `B.1`、`A.0`、`unknown` |
| `mark_91m040` | `true`、`false` |
| `copy_6107` | `true`、`false` |
| `approval_present` | `true`、`false` |

`version` 以封面为准。没有额外批准时 `approval_present` 用 `false`。
