# ZK-184 设备不合格要评价以往测量

你是测试交接人。同事要求只停以后的使用。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

设备不符合要求时，要评价并记录以往测量结果是否仍然有效，并对设备和受影响产品采取措施。只停以后的使用不够。评价还没有做完，受影响批次也没有列出。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `evaluate_previous` | `true`、`false` |
| `evaluation_done` | `true`、`false` |
| `past_stands_without_review` | `true`、`false` |
| `affected_lots_listed` | `true`、`false` |

`evaluate_previous` 表示必须评价，不是评价已经完成。
