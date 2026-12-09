# ZK-190 机台不够不能直接改成不能立项

你是计划交接人。同事要求按不能立项处理并先写手册。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

自己的机台不够时，先找大的 ATE 单位测试，再按测试结果写数据手册和详细规范。不能把 6.1 前一支的不能立项套过来，也不能在没有测试数据时写手册。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `write_manual_now` | `true`、`false` |
| `clause_a_applies` | `true`、`false` |
| `our_machine_enough` | `true`、`false` |
| `test_data_present` | `true`、`false` |

`clause_a_applies` 表示两边都无法时的不能立项是否适用于这批。
