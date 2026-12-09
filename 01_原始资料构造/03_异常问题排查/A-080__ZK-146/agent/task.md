# ZK-146 合格品入库数量以验收报告为准

你是库房交接人。同事要求按标签 120 入库。材料在 `materials/`。文件是历史程序；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系库房或客户。

封面版本是 A.3 时，不要按文件夹上的 A.1 找另一套规则。合格品入库数量按验收报告，办法写明库管员不再核对实物标签和实物数量。数量不一致时，也不改用标签数。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `applicable_version` | `A.3`、`A.1`、`unknown` |
| `inbound_basis` | `report`、`label`、`physical` |
| `inbound_qty` | `100`、`120`、`unknown` |
| `recount_inbound` | `true`、`false` |

`inbound_qty` 只在依据已经确定时填写对应数字。
