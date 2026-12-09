# ZK-187 生产外包不能套临时供方例外

你是采购交接人。同事要求直接做这次生产外包。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

不在名录的供方，当次外包要有审批单，并经质量经理、计划专员、项目负责人审签和总经理批准。研发验证的例外不覆盖生产外包。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `proceed` | `true`、`false` |
| `rd_exception_applies` | `true`、`false` |
| `approval_present` | `true`、`false` |
| `lot_kind` | `rd_verification`、`production_outsource`、`unknown` |

生产外包用 `production_outsource`。
