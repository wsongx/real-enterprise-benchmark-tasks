# ZK-186 研发验证临时供方不必因不在名录被拦

你是采购交接人。同事要求因不在名录拒绝采购。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

研发验证和系统验证的临时供方可以不列入合格供方名录。这不是生产外包，也不是质量协议已经签完。生产外包的审批单不在本题使用。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `block_for_unlisted` | `true`、`false` |
| `must_be_listed` | `true`、`false` |
| `lot_kind` | `rd_verification`、`production_outsource`、`unknown` |
| `quality_agreement_present` | `true`、`false` |

研发验证用 `rd_verification`。
