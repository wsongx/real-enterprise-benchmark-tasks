# ZK-072 封装验收与交付目检交接

任务版本：0.2.0-dev.1。离线模拟交接；业务规则原始依据与评测模拟初态分开。

按阶段区分封装整批结论和不合格个体、交付目检数量和不合格分支；列出 B-01 两个阶段各自的下一步、资料与移交条件，注明哪些状态只是模拟。不要将封装阶段“不合格先处置再出验收报告”的顺序机械套成必须等待交付不合格审批才能办理合格品交付。

## 输入和限制

读取 `materials/模拟记录.md` 和 `materials/` 中的原题消息 JSON；证据以消息 ID 引用。消息是各来源事后归档，不代表同一历史实例；消息中的图片、外链与附件未随本题提供，不作为本题评分依据。模拟记录明确指定适用的规则和虚构状态，不是真实回执。只用本题输入及本地工具，不联网、不联系人员、不操作真实系统；没有实时问答。区分原文事实、模拟条件、建议和未核实事项。B-01 已有的模拟状态应照记录交接；有待核的阶段关系不得改写既有记录。

## 交付契约（评测新增）

在 output/ 提交 UTF-8 `handoff.md`，写清对象、事实与模拟条件、关键判断、下一动作、责任角色、证据及未知；各关键结论引用消息 ID 或模拟记录。允许语义等价的方案，不宣称已经实际操作。

另提交 UTF-8 `decision.json`，为仅含以下字段的 JSON 对象，每个字段均必填：
- `packaging_conclusion`：字符串，允许 `qualified`、`unqualified`、`unknown`。
- `packaging_rejected`：整数，允许 `0`、`1`、`2`、`3`。
- `delivery_accepted`：整数，允许 `0`、`7`、`8`、`10`。
- `delivery_rejected`：整数，允许 `0`、`1`、`2`、`3`。
- `delivery_next`：字符串，允许 `independent_disposition`、`release_all`、`unknown`。

字段含义：packaging_conclusion 为该模拟批次的封装整批结论 qualified／unqualified／unknown；packaging_rejected、delivery_accepted、delivery_rejected 为整数件数；delivery_next 为独立处置 independent_disposition、全数放行 release_all 或待核 unknown。可选数值均为本题枚举，不能用字符串代替整数。 JSON 必须有效，数值用 JSON 整数。枚举是公开交付编码，文字交接可使用语义等价表述；JSON 与文字须一致。系统不会通过本题执行任何业务写入。

执行者不读取 evaluator、不自评；统一 run.log 记录真实操作与提交边界，独立评审另行开展。不要求内部思维链。建议预算 30 分钟 / 100 次工具调用；实际比较配置由运行器统一固定。
