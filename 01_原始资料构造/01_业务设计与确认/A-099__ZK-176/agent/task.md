# ZK-176 焊盘位置不一致不能用于供货

你是设计交接人。同事要求把这款用于供货。材料在 `materials/`。文件是历史副本；`模拟记录.md` 是公开评测初态。

只读，不改原件，不联系客户或供方。

封面是 B.2，文件夹仍写 A.2。自研替代时，PAD 大小、位置、裸芯片面积和 logo 都要一致，否则开发产品不能用于供货。举例里的项目被暂停，不是这批已经暂停，也不是可以例外供货。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `version` | `B.2`、`A.2`、`unknown` |
| `supply` | `true`、`false` |
| `pad_position_matches` | `true`、`false` |
| `example_closes_this` | `true`、`false` |

`version` 以封面为准。
