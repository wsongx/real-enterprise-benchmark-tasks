# ZK-192 同一编带上的27和52不能维持三行入库

你是库房交接人。同事要求按转写里的另两个数字合并，并维持已经审核的三行。材料在 `materials/`。历史文件保持原样；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系计划、库房或客户。

先把两份转写里反复出现的数量和只出现一次、随即改口的数量分开。再判断库房这次实际做了什么，以及南宁那句是不是已经证实的原因。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `reel_lines` | `27_52`、`27_502`、`17_52` |
| `action` | `rollback`、`keep_inbound`、`merge_now` |
| `root_cause` | `unconfirmed`、`nanning_mixed` |
| `batch_rule` | `unknown`、`explained` |

`27_52` 表示分不开的两行。`rollback` 表示退回计划，不是已经改完单。
