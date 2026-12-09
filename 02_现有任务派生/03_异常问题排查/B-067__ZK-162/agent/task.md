# ZK-162 十只及以上的包装受损不能直接同意退换

你是质量交接人。同事要求直接同意这 12 只退换。材料在 `materials/`。文件是历史管理办法；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。

防护不当且数量达到 10 只时，不同意退换，并把现象反馈给用户。少于 10 只的直接同意不能套用。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `agree_return` | `true`、`false` |
| `under_10_applies` | `true`、`false` |
| `feedback_required` | `true`、`false` |
| `qty_band` | `under_10`、`ten_or_more`、`unknown` |

12 只用 `ten_or_more`。
