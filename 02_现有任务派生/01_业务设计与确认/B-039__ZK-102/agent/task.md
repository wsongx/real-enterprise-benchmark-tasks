# ZK-102 已选人但检验内容缺失的逐行交接

任务版本：0.1.0-dev.1。离线模拟验收交接。判断各行是否具备安排信息、缺什么及如何继续；说明完成所有应做任务前的限制。不得推定整批提交事务行为或实际派工已发生。

读取 `materials/` 的原题冻结消息和模拟记录，引用消息 ID 与模拟记录。原消息是可能含后续编辑的导出存档；未提供的图片、外链及附件不作为评分依据。模拟事项、状态和适用关系均为评测设定，非历史事实或真实回执。只读材料、使用本地工具，不联网、不联系人员、不写真实系统。

## 交付契约（评测新增）

在 output/ 提交 UTF-8 `handoff.md`，按行写出对象、状态、下一动作、派工和完成条件、证据依据及未知边界，全文须与结构化字段一致。接受语义等价的可行方案，不得伪造实际办理。

另提交 `decision.json`，仅包含且必须包含以下字符串字段：
- `L1`：`ready`（人员和内容完整）、`missing_person`、`missing_content`。
- `L2`：`ready`、`missing_person`、`missing_content`。
- `optional`：`not_selected` 或 `selected`。
- `dispatch`：`not_evidenced`（未提供实际派工回执）、`completed`。
- `acceptance`：`not_evidenced`（未提供全部应做任务完成回执）、`completed`。

机器核对字段，业务解释与全文反证由人工评审。不得读取 evaluator 或自评，真实执行和提交使用统一 run.log。建议预算 30 分钟／100 次工具调用。
