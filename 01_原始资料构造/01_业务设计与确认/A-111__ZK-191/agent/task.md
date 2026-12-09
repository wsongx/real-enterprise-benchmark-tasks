# ZK-191 五所现在不因四院条款追加设计人员说明

你是认证交接人。同事要求现在补上四院的这项资料。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

设计人员和工艺使用说明是四院提出的。注写明 5 所目前还未提出。还未提出不是永远不需要。混合电路电源模块那句同样是暂未要求，不在本题另判。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `required_now` | `true`、`false` |
| `siyuan_binds_5suo` | `true`、`false` |
| `never_required` | `true`、`false` |
| `request_present` | `true`、`false` |

`required_now` 只表示这批 5 所资料现在是否必须有这项。
