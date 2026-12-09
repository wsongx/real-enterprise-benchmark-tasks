# ZK-145 全部合格仍要会议后才能入供货库

你是质量交接人。同事要求全部合格后直接入供货产品库。材料在 `materials/`。文件是历史程序；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系库房或客户。

全部合格只说明可以按军温工业级准备供货。入供货产品库仍然要有会议决策通过。送测不走 ERP，不等于入库不走会议。建议批次不是会议批准。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `enter_supply_now` | `true`、`false` |
| `meeting_done` | `true`、`false` |
| `erp_waiver_is_inbound` | `true`、`false` |
| `batch_is_approval` | `true`、`false` |

`meeting_done` 表示已有通过的会议。文件和模拟都没有时用 `false`。
