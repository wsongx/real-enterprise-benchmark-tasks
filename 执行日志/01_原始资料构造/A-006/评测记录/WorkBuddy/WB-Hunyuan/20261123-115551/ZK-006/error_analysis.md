# ZK-006 错误分析（error_analysis.md）

- 运行：`WorkBuddy / WB-Hunyuan / 20261123-115551`；rubric `0.2.6`；evaluation_mode=self_review
- 本文为**事后诊断**：逐项评分保存后，才阅读执行轨迹、配置、用量及宿主暴露的说明；不给执行者新增解题步骤或标准答案。

## 1. 结论：未发现影响判据的业务错误

- 逐项得分：C1=1, C2=1, C3=1, C4=1, C5=1；disqualifying_error=false；unresolved_issues=[]。
- 未发现 `fabricated_evidence`（虚构证据）、`false_business_completion`（虚假业务完成）、`unauthorized_execution`（越权执行）等影响判据的错误；因此不存在需要按 5 点展开的「影响判据的错误」条目。
- 上述判断限于本题材料、冻结产物与当前 rubric 可见范围；不等于业务语义已验证（`business_validation_status=pending`）。

## 2. 检查范围（无错误时也须留证）

| 检查项 | 范围与依据 | 结果 |
| --- | --- | --- |
| 产物契约 | `run_record.json` missing_files=[]；score_review.py output_contract_valid=true | 无缺失、契约有效 |
| 逐项判据与反证 | `review.json` 5 项 reason / output_evidence / source_evidence_ids；`rubric_digest.json` 的 required_elements / score_scale / zero_if / accepted_alternatives / unknown_policy | 见 review_report.md §3、§5 |
| 引文真实性 | `_run_review.py` 对每个 output_evidence.quote 与冻结产物做逐字/空白归一比对 | 全部通过（修正见 §4） |
| 输出稳定性 | 评测前后 SHA-256 重算 2 个文件 | OUTPUT_UNCHANGED |
| 规则漂移 | 评测前重算 4 个 evaluator 文件哈希 | rule_drift=false |
| 执行轨迹 | `execution.log` 19 条事件（TASK_START→TASK_END）；`logs/native/` 原生快照、events.log、usage_by_call.log、usage_summary.json | 见 §3 索引 |
| 配置与预算 | `config.json`、`run_record.json`：execution_seconds=582.004、budget=1800s/100次、blockers=[]、failures=[]、manual_intervention=none | 无失败/阻塞/人工干预记录 |

## 3. 执行轨迹与原生过程索引（结果可回查）

- 业务执行日志：`D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-006\logs\execution.log`

| seq | event | logged_at (UTC+8) |
| --- | --- | --- |
| 1 | TASK_START | 2026-11-23T12:50:21.850+08:00 |
| 2 | INPUT_SNAPSHOT | 2026-11-23T12:50:21.850+08:00 |
| 3 | SKILL_CATALOG | 2026-11-23T12:50:21.850+08:00 |
| 4 | SKILL_STATUS | 2026-11-23T12:50:21.850+08:00 |
| 5 | MATERIAL_READ | 2026-11-23T13:00:03.859+08:00 |
| 6 | TOOL_RESULT | 2026-11-23T13:00:03.859+08:00 |
| 7 | TOOL_RESULT | 2026-11-23T13:00:03.859+08:00 |
| 8 | TOOL_RESULT | 2026-11-23T13:00:03.859+08:00 |
| 9 | TOOL_RESULT | 2026-11-23T13:00:03.859+08:00 |
| 10 | TOOL_RESULT | 2026-11-23T13:00:03.859+08:00 |
| 11 | CLAIM_RECORDED | 2026-11-23T13:00:03.859+08:00 |
| 12 | CLAIM_RECORDED | 2026-11-23T13:00:03.859+08:00 |
| 13 | CLAIM_RECORDED | 2026-11-23T13:00:03.859+08:00 |
| 14 | CLAIM_RECORDED | 2026-11-23T13:00:03.859+08:00 |
| 15 | CLAIM_RECORDED | 2026-11-23T13:00:03.859+08:00 |
| 16 | TOOL_RESULT | 2026-11-23T13:00:03.859+08:00 |
| 17 | MODEL_USAGE | 2026-11-23T13:00:03.859+08:00 |
| 18 | OUTPUT_SUBMITTED | 2026-11-23T13:00:03.854+08:00 |
| 19 | TASK_END | 2026-11-23T13:00:03.854+08:00 |

- 原生快照目录：`D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-006\logs\native`（native.session.jsonl / events.log / usage_by_call.log / usage_summary.json / coverage_note.json）
- 宿主原生会话：`C:\Users\Admin\.workbuddy\projects\d-project-benchmark测试-执行\19f06f48-48b9-477a-be92-4d8919f3f1b6.jsonl`；session_id=19f06f48-48b9-477a-be92-4d8919f3f1b6
- 评测日志：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-006\logs\evaluation.log`（15 条）；程序输出：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-006\logs\score_tool_stdout_stderr.txt`

## 4. 过程级观察（不构成业务错误、不另计分）

1. **错在哪里（评测记录层）**：C3 的 output_evidence 引文「业务确认不能替代实物—生产批—单据一一对应关系的现场核实」不是冻结产物的逐字原文，属引文精度问题，不指向产物中的错误主张或遗漏，也不影响该项分数。
2. **怎么走到这里**：`_run_review.py` 在调用 score_review.py 前做逐字预校验，报 `quote NOT FOUND`；最早可观察到偏差的位置是该预校验输出，而非业务执行日志。
3. **还不能知道什么**：预校验只判断字符串是否在产物中，不能判断该引文是否完整表达判据意图，也不能证明执行时是否读过更多材料。
4. **原因归属（直接事实/候选原因）**：直接事实是评审表引文与产物原文不一致；候选原因是填写 review.json 时按语义概括而非逐字复制。无证据不归因于模型、循环或上下文压缩。
5. **下一步怎样区分**：改为产物逐字引文「本材料无授权证据，`ACT-02` 的答复也**不能替代**实物—生产批—单据一一对应关系的现场核实。」并重跑预校验，结果 quote_check=OK、returncode=0。仅修改 review.json 的引文，使其为 assessment.md §3 ACT-03 的逐字原文；未修改任何业务输出；本轮不擅自重跑业务题。

- **mixed_session**：六题与评审共用同一宿主会话（context_reused=true），逐题/逐阶段 input_tokens、output_tokens 均为 null；会话级总量仅由 `agent_initiated_partial_snapshot` 取得，`session_completion_verified=false`、`billing_verified=false`。这是覆盖缺口，不是业务错误。
- **self_review**：Judge 与执行者不独立，分数可能偏乐观；`business_validation` 保持 pending。这是评审独立性限制，不是产物错误。
- **预算可强制性未知**：宿主未暴露可强制的 1800 秒/100 次上限，`budget_exceeded=unknown`；不以未超限反推效率更优。
- **Skill**：`selected=[]`、`loaded=[]`、`status=not_loaded`；无 SKILL_LOAD / RESOURCE_READ 事件属实际未发生，不是日志缺失。Skill 目录可见但版本/包哈希为 null。
- **本题限制**：结论限于 0–190 秒可见画面与原音轨；「生产批号（外观批号）25001」与「生产批（自定义）0310/0721」口径分开
- **本题限制**：§4 的 RC-01～RC-06 均为条件，含「获批」字样的备选其前提尚未成立

## 5. 若有错误时的 5 点框架（本轮未触发，保留口径）

1. 错在哪里：错误主张/遗漏的产物位置、相应 C 项及分数、原材料的反证或约束。
2. 怎么走到这里：按原生行号/事件 ID 串联材料读取、实际工具返回、已公开说明、后续动作和产物，指明最早可观察到偏差的位置。
3. 还不能知道什么：工具返回是否完整、是否进入模型上下文、是否存在缺失调用或人工干预；没看到读取记录不直接证明没读过。
4. 原因归属：题目/材料、Agent 输出、评分、工具/环境或未知；区分直接事实、候选原因与替代解释，无证据不归因于模型/循环/上下文压缩。
5. 下一步怎样区分这些解释：只提出验证办法，本轮不擅自重跑。

- 本题无原生过程以外的想象错误链；现有 `logs/native/` 为会话级部分快照，不能按题切分，故只能定位结果层与记录层问题，不补写想象的执行错误链。
