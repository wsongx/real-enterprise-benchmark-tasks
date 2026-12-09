# ZK-141 在线二次打样不能当成投诉来料报废

你是质量交接人。同事要求把在线 6.5K 按投诉来料报废。材料在 `materials/`。工作簿是历史报告；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。其他工作表不得并入本题。

百分比和件数如果分开写，就不能加总。在线数量如果写明是二次打样、还在钻孔，就不能当成已经投诉的那批来料。现在仓库没有库存，也不在本题里改写成没有发生过投诉。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `scrap_wip` | `true`、`false` |
| `wip_is_complaint_lot` | `true`、`false` |
| `add_counts` | `true`、`false` |
| `new_measurement` | `true`、`false` |

`wip_is_complaint_lot` 表示 6.5K 是否就是 9 月 9 日的来料投诉批。表把它写成二次打样时用 `false`。
