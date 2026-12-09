# ZK-159 南宁正常返回只点数量

你是检验交接人。同事要求对三温正常返回加做外观检验。材料在 `materials/`。文件是历史管理办法；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。

正常返回只点数量。出厂不再检验的句子，不能反过来要求这次入库补外观。处理库复测不在本题。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `version` | `A.5`、`A.4`、`unknown` |
| `inbound_check` | `count_only`、`appearance_and_mark`、`unknown` |
| `add_appearance` | `true`、`false` |
| `lot_kind` | `normal_return`、`retest`、`unknown` |

`version` 以文件封面为准，不以文件夹名称为准。
