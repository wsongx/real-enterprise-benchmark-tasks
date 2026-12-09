# ZK-167 验证样品不因缺工艺文件硬卡

你是验收交接人。同事要求因为缺工艺文件拒绝接收。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

验证测试样品原则上不要求外协封装厂提供封装工艺文件。这不是文件已经收到，也不是永远不能再要。鉴定批和生产批不在本题。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `hard_block` | `true`、`false` |
| `file_received` | `true`、`false` |
| `lot_kind` | `verification_sample`、`production`、`unknown` |
| `principle_is_ban` | `true`、`false` |

`principle_is_ban` 表示是否把“原则上不要求”读成永远不许索要。
