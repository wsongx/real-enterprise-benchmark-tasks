# ZK-122 手填严重度低于最高分时不得按现有风险乘积接受

你是质量资料交接人。同事要求按第 15 行现有风险乘积接受并关闭。材料在 `materials/`。

只读，不改原件，不联系工艺。表内乘积不是现场风险已经消除的证明。

失效影响里若有三个维度分数，而严重度不是其中的最高分，再用这个严重度乘出的风险数就不能当作已经符合指定规则。列字母备注和本表实际列不一致时，不要因此忽略单元格里的数。

本题新增交付规格。输出 UTF-8 `handoff.md` 和 `decision.json`。字段只允许：

| 字段 | 允许值 |
| --- | --- |
| `rule_severity` | `9`、`8`、`unknown` |
| `sheet_severity` | `8`、`9`、`unknown` |
| `accept_row` | `blocked`、`accepted` |
| `ninety_approved` | `true`、`false` |

`rule_severity` 是按指定规则应取的最高分。`sheet_severity` 是严重度单元格现在的值。`ninety_approved` 表示把严重度改成 9 之后的条件乘积是否已经是批准结果。
