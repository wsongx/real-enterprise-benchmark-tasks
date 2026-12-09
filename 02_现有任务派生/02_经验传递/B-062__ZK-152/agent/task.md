# ZK-152 批号为空不能改去新建调拨申请

你是库房交接人。同事要求因为批号为空而新建调拨申请。材料在 `materials/`。转写和录像是同一次培训；`模拟记录.md` 是公开评测初态。

只读，不改原件，不操作系统。

空批号表示这张下推单据还没有选库存，要在原单上选择。入口是已有尾号 2039 的列表，下推用直接调拨单。空批号不是新建申请的理由。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `open_target` | `list_2039`、`new_request`、`unknown` |
| `push_doc` | `direct_transfer`、`distributed_out`、`unknown` |
| `create_new` | `true`、`false` |
| `empty_batch_means` | `select_stock`、`new_document`、`unknown` |

`empty_batch_means` 表示空批号在这次讲解里代表什么。
