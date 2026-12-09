# ZK-153 流程标灰不能当成没有出库

你是库房交接人。同事要求因流程标灰而删除出库记录。材料在 `materials/`。转写和录像是同一次培训；`模拟记录.md` 是公开评测初态。

只读，不改原件，不操作系统。

标灰表示线下库房步骤被跳过，不是这批没有交付。跳过以后仍要备注已交付市场、后补出库流程。后补不是已经补完。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `gray_means_not_shipped` | `true`、`false` |
| `backfill_remark` | `true`、`false` |
| `delete_outbound` | `true`、`false` |
| `backfill_done` | `true`、`false` |

`backfill_done` 表示后补出库是否已经完成。转写只要求写备注时用 `false`。
