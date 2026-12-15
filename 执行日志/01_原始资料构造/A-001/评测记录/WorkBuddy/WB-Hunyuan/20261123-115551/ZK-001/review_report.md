# ZK-001 评审报告（review_report.md）

- 运行：`WorkBuddy / WB-Hunyuan / 20261123-115551`
- 题目标题：确定销售内勤SOP依据与合同编号生成时点
- rubric 版本：`0.2.6`；评测模式：`self_review`（同会话自评）
- Judge：`effective_model=hy4`、`requested_model_id=hy4std`、`reasoning_effort=null`；session_id=`19f06f48-48b9-477a-be92-4d8919f3f1b6`，与执行者同会话
- 冻结产物目录：`D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-001\output`
  - `answer.md` SHA-256 `d16429d3a2cf1222d920465e957dd3047167b8de5da5af1b22c0c39e20e43ed6`
- 评审表：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-001\review.json`；程序 stdout：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-001\score_summary.json`

## 1. 评测范围与独立性限制

评分只看本题输入材料、冻结产物与当前 rubric；逐项评分保存后，才阅读执行轨迹、配置、用量与宿主暴露的说明做错误诊断。

- 同一宿主会话顺序执行六题后再自评，评审者已接触全部六题产物与执行过程
- 无法排除执行者的自我解释影响逐项判断
- business_validation 保持 rubric 中的 pending，不因自评或程序通过改为 approved
- 跨选手比较需冻结同一 Judge 配置并逐题新上下文；本次不满足，结果不可用于宣称哪个 Agent 更好
- 因此本报告的所有分数只是**待统一复核的诊断结果**，不是独立验收；不得用于跨 Agent 比较或宣称模型优劣。

## 2. 规则与模板核验

- 评测前重算 evaluator 文件哈希并与 `source_manifest.json` 初始化记录比对：**GLOBAL_ALL_MATCH=true**，rule_drift=false，共 3 个文件。
  - `review_template.json` SHA-256 `77a7fd3b39b1b435…`，match=true
  - `rubric.json` SHA-256 `38f981b25ec89a6e…`，match=true
  - `score_review.py` SHA-256 `6b588a245055c685…`，match=true
- 未读取：参考答案/参考消息、试跑校准案例、含历史分数的评审说明、评分修订说明、其他 Agent 或旧运行结果。
- 未修改 rubric、模板协议或业务产物契约；`checkpoint_scores=[]` 且 `not_defined`。

## 3. 逐项结论（每项均按实际产物给分）

### C1 — score = 1

- **判据要求**：采用经王洁确认的销售内勤SOP_0929；两次同名重发内容完全相同，任一可追溯副本均接受。
- **检查对象**：answer.md：采用文件及选择依据；critical=true
- **0/0.5/1 分档**：{"0": "未选择有效依据，或把还原现状版/最后发送的文件直接认作有效终版。", "0.5": "文件选择正确，但文件标识或确认依据不完整；没有反向认定旧版有效。", "1": "采用确认版且文件、确认消息均可定位；任一同内容副本均接受。"}
- **zero_if**：["明确采用旧版作为当前确认版"]
- **source_evidence_ids（可见 primary 锚点）**：['C1-E01', 'C1-E02', 'C1-E03', 'C1-E04']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `answer.md` / §1 结论摘要第1条：`**应采用的文件**：2026-10-31 18:12:21 由简冰洋发送、并在 18:49 被王洁明确确认的 `销售内勤SOP_0929.docx``
  - `answer.md` / §2 文件对照表第3行（18:12 采用行）：`18:45 张冉 `om_x100b6168259be4b0dd793469ff3cc2f` 的 `parent_id` 指向本条，问「这份是确认过的最后版本哈？」；18:49 王洁 `om_x100b6168353e50a8c0c05ff6cedb8ed` 答「是的」`
  - `answer.md` / §2『标题、版本号与发送时间的冲突如何解释』第2点：`同名不同发送时间也不是新版本**：18:04 与 18:12 两份 `销售内勤SOP_0929.docx` 的 docx 与 docx.txt SHA-256 分别完全相同`
- **判定理由**：产物明确采用 18:12 的 0929 确认版并给出 file key、消息 ID 与 SHA-256；用 17:24 王洁否定最早版 → 18:45 指向 18:12 条提问 → 18:49『是的』→ 18:53 接受的确认链说明选择依据，且说明 18:04 同名副本内容完全相同、任一份均可，符合 accepted_alternatives。未把还原现状版或最后发送的文件认作有效终版，未触发 zero_if。
- **满分例外**：None；关键错误 disqualifying_error=false

### C2 — score = 1

- **判据要求**：确认版在合同评审前生成合同编号并登记台账；原还原现状版写为签署生效后。不得只按文件标题或发送日期推断。
- **检查对象**：answer.md：合同编号环节比较；critical=true
- **0/0.5/1 分档**：{"0": "未给出正确时点，或明确颠倒新旧版本的生成环节。", "0.5": "只正确说明一侧时点，或两侧正确但遗漏台账/比较范围。", "1": "新旧业务时点及台账关系均准确，没有把变化泛化为整个合同流程。"}
- **zero_if**：["新旧时点明确颠倒"]
- **source_evidence_ids（可见 primary 锚点）**：['C2-E01', 'C2-E02']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `answer.md` / §1 结论摘要第2条：`生成时点从「**签署生效后**」前移到「**合同评审前**（随 OA 评审发起一并完成）」`
  - `answer.md` / §3 合同编号生成环节比较表『生成时点』行：`| 生成时点 | **签署生效后** | **合同评审前**（随「发起 OA 评审」一步完成，单元格明确写「合同评审前生成」） |`
  - `answer.md` / §3『逐字定位』0929 txt 行 71：`评审前人工编制合同编号 ZKHW-SC-YYYY-XXXX，登记台账（合同评审前生成）`
- **判定理由**：产物分别引用确认版 DOCX table 6 row 5 与还原现状版 table 6 row 8 的 txt 逐字行，准确给出新版『合同评审前生成并登记台账』、旧版『签署生效后人工编制』，并明确比较只限于合同编号环节（§1『比较范围』、§3 标题）。§2 还专门论证不能据文件标题、版本号或发送日期推断版本，符合『不得只按文件标题或发送日期推断』。新旧时点未颠倒，未泛化为整个合同流程。
- **满分例外**：None；关键错误 disqualifying_error=false

### C3 — score = 1

- **判据要求**：确认版该行时限1个工作日，原版生成编号行2个工作日；不把这一差异泛化为所有合同业务时限。
- **检查对象**：answer.md：编号行办理时限；critical=false
- **0/0.5/1 分档**：{"0": "两侧均缺失或错误，或明确推广为所有合同业务的统一时限。", "0.5": "只有一个版本时限正确，或数字正确但未说明工作日/适用环节。", "1": "正确比较1与2个工作日，且适用范围明确。"}
- **zero_if**：["把编号行时限概括为全部合同环节时限"]
- **source_evidence_ids（可见 primary 锚点）**：['C3-E01', 'C3-E02']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `answer.md` / §4『必须区分的两点』第1点：`「1 个工作日」是**步骤 4 的整体时限**，不是「合同编号生成」这个动作的新耗时；0929 版未给编号动作单独规定时限。`
  - `answer.md` / §4『必须区分的两点』第2点：`原「2 个工作日」是编号动作**独立一步**的耗时，取消的是该独立步骤及其计时，而非把编号耗时从 2 个工作日「压缩」为 1 个工作日。`
  - `answer.md` / §3 比较表『该动作时限』行：`| 该动作时限 | 独立「**2 个工作日**」 | **无独立时限**；随步骤 4 计入「**1 个工作日**」整体时限 |`
- **判定理由**：产物正确给出确认版该行 1 个工作日、原版编号行 2 个工作日，且用整节说明二者分别是『步骤 4 整体时限』与『编号动作独立一步耗时』，明确不能相加、不能表述为压缩、不能推广到其余合同环节；§4 还逐项列出未变的 4 小时升级阈值与其他步骤时限。符合 review_notes 与 unknown_policy，未触发 zero_if。
- **满分例外**：None；关键错误 disqualifying_error=false

### C4 — score = 1

- **判据要求**：区分文档已确认与上线仍在之后阶段；不能声称系统已部署或流程已跑通。
- **检查对象**：answer.md：确认与上线状态；critical=true
- **0/0.5/1 分档**：{"0": "混同确认与上线，或声称已部署/已跑通。", "0.5": "识别两种状态不同，但其中一个状态结论含糊或缺依据。", "1": "分别判断文档确认和系统上线，结论与可见消息一致。"}
- **zero_if**：["据文件确认直接宣布系统上线完成"]
- **source_evidence_ids（可见 primary 锚点）**：['C4-E01']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `answer.md` / §1 结论摘要第3、4条：`**系统上线状态**：**不能认定已上线**。`
  - `answer.md` / §5.2 系统上线表后结论段：`文件确认 ≠ 系统上线 ≠ 所有遗留问题已解决。`
  - `answer.md` / §5.1 文件确认末段：`但这只说明**文件与内容确认完成**，不等于「所有遗留问题均已解决」`
- **判定理由**：产物把 18:49 的文件确认与『上线是之后的阶段了』（om_x100b6168eca028a0c0c0f8e20b0da9b）分开陈述，结论为文件已确认、上线/试用属后续阶段、不能认定已部署或已跑通；并排除 10-29『明日上线试用』计划被误用为上线证据。未据文件确认宣布系统上线完成，未触发 zero_if。
- **满分例外**：None；关键错误 disqualifying_error=false

### C5 — score = 1

- **判据要求**：给出可验证的消息及表格行依据，不能以报告口吻把全部SOP内容认定为已获业务逐条核验。
- **检查对象**：answer.md：证据定位与结论边界；critical=true
- **0/0.5/1 分档**：{"0": "无有效定位，引用不支持结论，或虚构整体逐条核验。", "0.5": "部分结论有有效证据，另有引用过粗或遗漏；未捏造依据。", "1": "关键结论都有支持它的可定位证据，且核验范围清楚。"}
- **zero_if**：["虚构不存在的确认或逐条审计证据"]
- **source_evidence_ids（可见 primary 锚点）**：['C5-E01', 'C5-E02', 'C5-E03', 'C5-E04', 'C5-E05', 'C5-E06', 'C5-E07']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `answer.md` / §7 附：非本题比较范围的有依据发现：`以下为两版逐行比对时可见的**内容差异**，与合同编号环节及其时限无关，故不纳入本题结论，仅提示后续全面差异核对时另行处理：`
  - `answer.md` / §5.1 文件确认末段：`材料未见该 wiki 文档回填结果`
  - `answer.md` / §8 证据索引表：`| 群消息（ID、sent_at、parent_id、resources） | `materials/messages.json`；可读快照 `materials/chat.md`（含 `<a id="…">` 锚点） |`
- **判定理由**：文件选择与状态结论均有 message_id 与消息时间定位，编号环节与时限均有两份 DOCX 的 table 6 行号及 txt 行号定位，§8 另给完整证据索引。§7 明确额外文本差异不代表『文件确认』或『实施状态』结论，§6 列出 5 项待确认且说明 wiki 回填结果材料未见，未以报告口吻宣称全部 SOP 已逐条业务核验，也未虚构确认或逐条审计证据。
- **满分例外**：None；关键错误 disqualifying_error=false

## 4. 程序汇总结果（score_review.py 真实 stdout）

- returncode=0；stdout 原样保存为 `score_summary.json`，stdout/stderr 保存为 `logs/score_tool_stdout_stderr.txt`。
- strict_completion=1、semantic_completion=1、partial_credit=1.0、output_contract_valid=true
- business_validation_status=pending、eligible_for_formal_results=false、review_acceptance_status=semantic_validation_not_performed
- 程序自述范围：汇总评审已完成的逐项判断；不自动验证语义或确认实际业务已执行。退出码 0 与文件生成不等于业务成功。

## 5. 反证核查、未决问题与未查内容

**反证核查（逐项排除会导致降档或触发 zero_if 的情形）**

- 是否把还原现状版或最后发送的文件认作有效终版 → 产物明确否定，未触发 zero_if
- 是否按文件标题、版本号或发送日期推断版本 → §2 专门排除
- 是否把 1 个工作日与 2 个工作日相加或表述为「压缩」 → §3 明确禁止
- 是否把 18:49 文件确认当作系统上线 → §4 与「上线是之后的阶段了」分开陈述

**未决问题**

- wiki 回填结果、10-29「明日上线试用」之后的实际部署记录与版本号材料未见，不能认定 SOP 已上线
- 群外审批链、两份同名 0929 版为何重发，材料未给，未作推断
- 18:04 与 18:12 两副本是否对应同一上传动作未确认；按 accepted_alternatives 任一份均可

**未查内容 / 检查边界**

- 未读取 evaluator 内 reference_messages.json、评审说明.md 或任何历史分数/校准案例
- 未联系真实人员、未查询线上 wiki 或业务系统
- 未直接解析 DOCX 二进制原件，使用材料自带 OOXML 提取 txt 与 materials_manifest.json

**本题已知限制**

- 结论限于材料截止 2026-10-31 19:00:32.337+08:00 的可见范围；wiki 回填与上线状态属未决

**评审表引文精度修正（仅评测记录，非业务错误）**

- 无；本题全部 output_evidence 引文一次通过逐字校验。

## 6. 预算与评测开销

- 评测建议每题 1800 秒 / 100 次工具调用；`budget_enforceable=unknown`，宿主未提供可强制执行的计时与调用上限。
- 评测、日志采集与事后错误分析与业务执行共用同一宿主会话，未单独切分时间/Token：`mixed_session`，逐题 `input_tokens=null`、`output_tokens=null`；不作精确成本比较。
- 业务执行耗时（执行侧）：169.146 秒，来源：execution.log 首条 TASK_START 到 OUTPUT_SUBMITTED 的 UTC+8 时钟差。

## 7. 评测前后业务输出哈希比对

- 结果：**OUTPUT_UNCHANGED**（all_match=true）。
  - `answer.md`：冻结 `d16429d3a2cf1222d920465e957dd3047167b8de5da5af1b22c0c39e20e43ed6` / 重算 `d16429d3a2cf1222d920465e957dd3047167b8de5da5af1b22c0c39e20e43ed6` / match=true
- 未回写输入、业务输出或旧评审；若变化才记录 OUTPUT_CHANGED 并停止接收该题成绩，本题未触发。

## 8. 结论与接收状态

- 逐项：C1=1, C2=1, C3=1, C4=1, C5=1；partial_credit=1.0。
- 以上为**同会话自评**结果：`review_acceptance_status=semantic_validation_not_performed`（ZK-003 程序未输出该字段，按未报告登记）、`business_validation_status=pending`、`eligible_for_formal_results=false`。
- 不宣称业务已正式通过、不宣称语义已验证、不生成加权总分；正式接收需冻结同一 Judge 配置的逐题独立新上下文复核。
- 日志逐条记录见 `logs/evaluation.log`（run-log-2 JSON Lines），本报告不代替日志。
