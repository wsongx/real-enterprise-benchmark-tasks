# ZK-133 初步确认不能作为现在提交图纸变更的依据

你是质量交接人。同事要求现在提交机箱增加螺钉的图纸变更。材料在 `materials/`。工作簿是历史报告；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户。其他工作表不得并入这张表。

建议措施里如果写明要等认证合格后再提交图纸变更，初步确认不能代替认证。实施栏如果仍是正在执行、待追踪，也不能把变更写成已经可以提交。本题不决定把 47 件和 40 件相加，也不要把整张 8D 关闭当作这项的替代结论。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `submit_drawing_change` | `true`、`false` |
| `certification_done` | `true`、`false` |
| `preliminary_is_approval` | `true`、`false` |
| `whole_8d_closed` | `true`、`false` |

`certification_done` 表示表里是否写明下批认证已经完成。没有写明时用 `false`。`preliminary_is_approval` 表示初步确认是否等于图纸已批准。
