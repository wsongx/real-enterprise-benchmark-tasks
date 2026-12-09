# ZK-198 周会上协议手册和关闭建议不是同一状态

你是周会记录交接人。同事要求把三件不同的事都推进或关掉。材料在 `materials/`。转写是历史记录；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系同事或客户。

只使用 2026-07-05 这一份周会妙记。协议、手册和关闭建议的状态不同。3005A 不要并进 3605A。项目细节留在计划会，不在本题补判。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `sign_3605a` | `true`、`false` |
| `restore_handbook` | `true`、`false` |
| `same_as_3005a` | `true`、`false` |
| `suggestion_closed` | `true`、`false` |

`suggestion_closed` 表示红利性那条建议是否已被领导确认关闭。
