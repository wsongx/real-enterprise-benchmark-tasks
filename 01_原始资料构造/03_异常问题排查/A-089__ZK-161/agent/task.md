# ZK-161 少于10只的用户原因可以直接同意退换

你是质量交接人。同事要求先谈方案再同意退换。材料在 `materials/`。文件是历史管理办法；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。

用户原因并且少于 10 只时，可以直接同意，不用先沟通处理方案。10 只及以上的防护不当是另一条，本题数量是 8。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `version` | `A.2`、`A.0`、`unknown` |
| `agree_return` | `true`、`false` |
| `plan_required` | `true`、`false` |
| `qty_band` | `under_10`、`ten_or_more`、`unknown` |

`version` 以封面为准。8 只用 `under_10`。
