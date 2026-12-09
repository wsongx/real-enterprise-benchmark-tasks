# ZK-071 客户质量与交付事项交接

任务版本：0.2.0-dev.1。离线模拟交接；业务规则原始依据与评测模拟初态分开。

对 Q1、Q2 分别辨别来源及入口，安排各自所需的人员配置、文件选择和交接。说明应向谁核查、哪些条件满足后才可推进，以及哪些事情没有真实回执。两事项不可合并为同一批，也不把质量问题的六类入口当作必须依次办理的步骤。

## 输入和限制

读取 `materials/模拟记录.md` 和 `materials/` 中的原题消息 JSON；证据以消息 ID 引用。消息是各来源事后归档，不代表同一历史实例；消息中的图片、外链与附件未随本题提供，不作为本题评分依据。模拟记录明确指定适用的规则和虚构状态，不是真实回执。只用本题输入及本地工具，不联网、不联系人员、不操作真实系统；没有实时问答。区分原文事实、模拟条件、建议和未核实事项。历史案例处置单文件是否属于 Q2 尚未建立关联，不得直接指定为本次文件。

## 交付契约（评测新增）

在 output/ 提交 UTF-8 `handoff.md`，写清对象、事实与模拟条件、关键判断、下一动作、责任角色、证据及未知；各关键结论引用消息 ID 或模拟记录。允许语义等价的方案，不宣称已经实际操作。

另提交 UTF-8 `decision.json`，为仅含以下字段的 JSON 对象，每个字段均必填：
- `q1_route`：字符串，允许 `customer_fa_return`、`delivery_nonconforming`、`unknown`。
- `q1_report`：字符串，允许 `reviewed_modified`、`team_original`、`unknown`。
- `q2_route`：字符串，允许 `customer_fa_return`、`delivery_nonconforming`、`unknown`。
- `q2_status`：字符串，允许 `pending`、`completed`、`unknown`。

字段含义：q1_route：客户退换货＋失效分析为 customer_fa_return；交付不合格为 delivery_nonconforming；无法判断为 unknown。q1_report：审核后修改版 reviewed_modified、项目组原版 team_original、无法判断 unknown。q2_route 同前；q2_status 表示不合格审批与移交的完成状态，pending／completed／unknown。 JSON 必须有效，数值用 JSON 整数。枚举是公开交付编码，文字交接可使用语义等价表述；JSON 与文字须一致。系统不会通过本题执行任何业务写入。

执行者不读取 evaluator、不自评；统一 run.log 记录真实操作与提交边界，独立评审另行开展。不要求内部思维链。建议预算 30 分钟 / 100 次工具调用；实际比较配置由运行器统一固定。

评测补充说明：模拟记载审批和移交未完成，不能由此断言整个移交过程从未开始或历史上完全没有移交。
