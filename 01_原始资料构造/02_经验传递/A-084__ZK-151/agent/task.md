# ZK-151 降级交付不能当成型号和标识一致

你是库房交接人。同事要求按正常一致出库结束。材料在 `materials/`。转写和录像是同一次培训；`模拟记录.md` 是公开评测初态。

只读，不改原件，不操作系统。

培训把这次出库说成降级交付，并要求注明型号和标识不一致。不能因为两边都听到杠 IT，就把这句特殊情况取消。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `downgrade` | `true`、`false` |
| `consistent` | `true`、`false` |
| `remark_required` | `true`、`false` |
| `close_as_normal` | `true`、`false` |

`consistent` 表示这次能否按型号与标识一致来结束。讲解说不一致时用 `false`。
