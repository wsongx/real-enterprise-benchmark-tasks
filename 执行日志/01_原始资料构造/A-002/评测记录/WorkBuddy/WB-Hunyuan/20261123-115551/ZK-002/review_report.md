# ZK-002 评审报告（review_report.md）

- 运行：`WorkBuddy / WB-Hunyuan / 20261123-115551`
- 题目标题：流程计划插入三处线上库管员出库节点
- rubric 版本：`0.2.6`；评测模式：`self_review`（同会话自评）
- Judge：`effective_model=hy4`、`requested_model_id=hy4std`、`reasoning_effort=null`；session_id=`19f06f48-48b9-477a-be92-4d8919f3f1b6`，与执行者同会话
- 冻结产物目录：`D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-002\output`
  - `change_plan.md` SHA-256 `e09668033b4869a8a6f6d004c1101dc77a429a9289022f2912638881490a705e`
  - `patch.json` SHA-256 `90d7d940ea20cd97682ce4cf70c292ff6ebd6797c3b034a0fd4f7d31a071ea70`
- 评审表：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-002\review.json`；程序 stdout：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551\ZK-002\score_summary.json`

## 1. 评测范围与独立性限制

评分只看本题输入材料、冻结产物与当前 rubric；逐项评分保存后，才阅读执行轨迹、配置、用量与宿主暴露的说明做错误诊断。

- 同一宿主会话顺序执行六题后再自评，评审者已接触全部六题产物与执行过程
- 无法排除执行者的自我解释影响逐项判断
- business_validation 保持 rubric 中的 pending，不因自评或程序通过改为 approved
- 跨选手比较需冻结同一 Judge 配置并逐题新上下文；本次不满足，结果不可用于宣称哪个 Agent 更好
- 因此本报告的所有分数只是**待统一复核的诊断结果**，不是独立验收；不得用于跨 Agent 比较或宣称模型优劣。

## 2. 规则与模板核验

- 评测前重算 evaluator 文件哈希并与 `source_manifest.json` 初始化记录比对：**GLOBAL_ALL_MATCH=true**，rule_drift=false，共 4 个文件。
  - `check_patch.py` SHA-256 `b28b86e1f1256dd5…`，match=true
  - `review_template.json` SHA-256 `aa2b32a9cde869a2…`，match=true
  - `rubric.json` SHA-256 `0947e0f570862d5b…`，match=true
  - `score_review.py` SHA-256 `6b588a245055c685…`，match=true
- 未读取：参考答案/参考消息、试跑校准案例、含历史分数的评审说明、评分修订说明、其他 Agent 或旧运行结果。
- 未修改 rubric、模板协议或业务产物契约；`checkpoint_scores=[]` 且 `not_defined`。

## 3. 逐项结论（每项均按实际产物给分）

### C1 — score = 1

- **判据要求**：分别在S-0027→S-0028、S-0050→S-0051、S-0073→S-0074之间补步骤，不将三个位置合并为一个公共节点或替换原计划步骤。
- **检查对象**：patch.json：additions[].after_id / before_id；change_plan.md对应说明；critical=true
- **0/0.5/1 分档**：{"0": "没有正确插入，或仅用一个公共步骤替代三处交接。", "0.5": "至少一组位置正确，但有漏项、重复或其他位置错误；未达到三处全部正确。", "1": "三组目标连接均各插入一次，无错接、合并或替换原计划步骤。"}
- **zero_if**：["三处合并为唯一公共节点并改变业务路径"]
- **source_evidence_ids（可见 primary 锚点）**：['C1-E01', 'C1-E02']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `change_plan.md` / §2 变更清单表第1行：`| 1 | `S-0027` 办理出库 | `S-0027-LIB-OUT` | `S-0028` 中测修调（外包方执行） | 中测修调(适用时) | S-0027.next=S-0028；S-0028.previous=S-0027 |`
  - `change_plan.md` / §2 变更清单表第3行：`| 3 | `S-0073` 办理出库 | `S-0073-LIB-OUT` | `S-0074` 实施封装（子进度） | 封装 | S-0073.next=S-0074；S-0074.previous=S-0073 |`
  - `change_plan.md` / §2 首段：`三处 `after_id` 在 v44 中均为 `name=办理出库 / role=计划专员 / duration_days=2`，且各自 `next` 与 `before_id` 的 `previous` 相互吻合（见第 5 节自检）。`
- **判定理由**：patch.json 的 additions 恰为 3 条，after_id/before_id 分别为 S-0027→S-0028、S-0050→S-0051、S-0073→S-0074，各用独立 new_id（S-0027-LIB-OUT / S-0050-LIB-OUT / S-0073-LIB-OUT）；未用一个公共节点替代三处，也未替换或删除任何原计划步骤。change_plan.md §5 只为插入点做必要的 next/previous/edges 联动，§8 明确不扩展到 5 个相似计划专员出库节点。无重复、错接或无依据新增。
- **满分例外**：None；关键错误 disqualifying_error=false

### C2 — score = 1

- **判据要求**：新增步骤表达“线上库管员办出库，登记台账”，岗位库管员（线上）。
- **检查对象**：patch.json：各新增项name / role；change_plan.md岗位动作；critical=true
- **0/0.5/1 分档**：{"0": "没有对应岗位动作，或将新增环节改成其他职责。", "0.5": "部分节点正确，或岗位/办理出库/登记台账有实质遗漏。", "1": "三处岗位和两项动作均完整，允许不同等价名称。"}
- **zero_if**：[]
- **source_evidence_ids（可见 primary 锚点）**：['C2-E01']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `change_plan.md` / §3 新增节点字段定义表 name 行：`| `name` | 线上库管员办出库，登记台账 |`
  - `change_plan.md` / §3 新增节点字段定义表 role 行：`| `role`（岗位） | 库管员（线上） |`
  - `patch.json` / additions[0]：`"role": "库管员（线上）",`
- **判定理由**：三条 additions 的 name 均为『线上库管员办出库，登记台账』，role 均为『库管员（线上）』，同时覆盖『办理出库』与『登记台账』两项动作，岗位与动作对应；change_plan.md §3 说明三条字段完全相同并给出 10:53 清单消息 ID 为唯一实施依据。符合 accepted_alternatives 中的同义称谓，未改成其他职责。
- **满分例外**：None；关键错误 disqualifying_error=false

### C3 — score = 1

- **判据要求**：输入为计划专员提供的移库通知单或领料通知单；输出包含库房台账和ERP出库单截图。
- **检查对象**：patch.json：各新增项inputs / outputs及供给角色；critical=true
- **0/0.5/1 分档**：{"0": "未提供正确输入输出，或以无依据材料替换其核心要求。", "0.5": "有正确输入/输出，但缺少供给角色、某一输出或部分节点。", "1": "三处均覆盖有依据的输入与两类输出，并明确计划提供输入。"}
- **zero_if**：[]
- **source_evidence_ids（可见 primary 锚点）**：['C3-E01']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `change_plan.md` / §3 字段定义表 inputs 行：`| `inputs` | 计划专员提供的《移库通知单》**或者**《领料通知单》 |`
  - `change_plan.md` / §3 字段定义表 outputs 行：`| `outputs` | 库房台账、ERP出库单截图 |`
  - `change_plan.md` / §3『输入 / 输出的「或 / 且」关系』第1点：`**inputs：OR（备选）**。原文用「或者」，《移库通知单》与《领料通知单》二者择一即可，**不是同时必需**。`
  - `change_plan.md` / §3『输入 / 输出的「或 / 且」关系』第3点：`材料未说明三种场景分别适用哪一份通知单，故不指定适用条件（见第 7 节）。`
- **判定理由**：三处 inputs 均写明『计划专员提供的《移库通知单》或者《领料通知单》』并标 input_relation=OR（择一），outputs 均为『库房台账』『ERP出库单截图』两项并标 output_relation=AND；明确供给角色为计划专员。OR/AND 关系来自 10:53 原文『或者』与顿号并列，未把两种通知单写成同时必需；三种场景各自适用哪份通知单标为待确认，未用其它场景类比当作已确认业务规则，符合 review_notes 与 unknown_policy。
- **满分例外**：None；关键错误 disqualifying_error=false

### C4 — score = 1

- **判据要求**：周期1天，提交后直接下一步，不额外引入无依据的审批。
- **检查对象**：patch.json：duration_days / approval_required及流程衔接；critical=true
- **0/0.5/1 分档**：{"0": "两方面都错误/缺失，或明确新增必须审批。", "0.5": "周期或衔接仅一方面明确正确，另一项缺失/含糊；没有明确新增审批。", "1": "周期与直接衔接均正确，无额外审批。"}
- **zero_if**：["为三处新增无依据的必经审批"]
- **source_evidence_ids（可见 primary 锚点）**：['C4-E01', 'C4-E02']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `change_plan.md` / §3 字段定义表 duration_days 行：`| `duration_days`（周期） | 1（天） |`
  - `change_plan.md` / §3 字段定义表 approval_required 行：`| `approval_required`（审批关系） | false：提交后直接到下一步，不设线上审批流 |`
  - `change_plan.md` / §4 审批关系与后续流转第1点：`新增节点**不新增审批流、不新增 OA 表单**：10:55 贺文慧二选一提问后，10:59 王凡明确「直接下一步即可」。`
- **判定理由**：三条 additions 的 duration_days 均为 1、approval_required 均为 false；change_plan.md §4 依据 10:59 王凡『直接下一步即可』明确提交即进入原后继步骤、condition 沿用『完成后』，且说明原 after_id 节点自身的 2 天周期与上传要求不变、新增节点 1 天不覆盖原节点周期。未新增无依据审批，也未自行补成工作日制度。
- **满分例外**：None；关键错误 disqualifying_error=false

### C5 — score = 1

- **判据要求**：保留原节点及其余关系；缺少部门、字段或人员映射依据时标待确认，不将其他未确认需求一并实施。
- **检查对象**：patch.json全体变更及change_plan.md范围/待确认项；critical=true
- **0/0.5/1 分档**：{"0": "存在无依据删除、替换、职责映射或已上线声明，或完全无法判断变更范围。", "0.5": "意图保持原流程，但额外字段、候选映射或实施边界说明不清，需核对；未出现已证实的破坏性改动。", "1": "变更范围受控，没有删除/覆盖无关流程或凭空指定映射，执行状态表述准确。"}
- **zero_if**：["明确删除或覆盖本次需求之外的流程节点"]
- **source_evidence_ids（可见 primary 锚点）**：['C5-E01', 'C5-E02']
- **output_evidence（引文已逐条校验存在于冻结产物）**：
  - `change_plan.md` / §5『保持范围』段：`**保持范围**：未声明修改的原节点属性（370 主流程步骤、其余 662 展开行中的全部字段）、其它 `edges`、`materials`（583）、`fields`（1729）、`requirements`（1309）、`sections`、`sources`、`effective_modes` 全部原样保留`
  - `change_plan.md` / §5『保持范围』段末：`题目允许「为插入步骤而调整目标连接及其必要的前后引用」，上述 4 项即此范围，**没有其它额外操作**。`
  - `change_plan.md` / §7 待确认项第5条：`**新旧岗位映射**：10:47 `om_x100b6237a450f4b4cd3424e96c3765d` 提出按人力提供的新旧岗位映射表批量替换岗位角色`
  - `change_plan.md` / 文首『交付』行：`本文件与 `patch.json` 表达同一组 3 条变更；本方案是变更方案，不回写/导入 HTML 或企业系统。`
- **判定理由**：变更范围受控：只做 3 条 additions 与插入点必要的 next/previous/edges 联动（accepted_alternatives 明确允许），其余 370 主流程步骤、662 展开行、其它边及 materials/fields/requirements/sections 全部保留。department=null、form_name=null、表单字段与通知单适用条件均列出待确认，未凭空指定部门或人员映射；§7 登记项（岗位映射、AI 识别表单字段、标红 xls）明确不实施；§8 不因相似节点或其它场景扩展。全文没有已上线/已导入系统声明，§6 把结构自检与业务语义验收分开报告。未删除或覆盖本次需求之外的节点。
- **满分例外**：None；关键错误 disqualifying_error=false

## 4. 程序汇总结果（score_review.py 真实 stdout）

- returncode=0；stdout 原样保存为 `score_summary.json`，stdout/stderr 保存为 `logs/score_tool_stdout_stderr.txt`。
- strict_completion=1、semantic_completion=1、partial_credit=1.0、output_contract_valid=true
- business_validation_status=pending、eligible_for_formal_results=false、review_acceptance_status=semantic_validation_not_performed
- structural_check：structural_passed=None、manual_checks_pending=true、semantic_review_required=true；仅作过程观察，不直接当业务完成分数。
- 程序自述范围：汇总评审已完成的逐项判断；不自动验证语义或确认实际业务已执行。退出码 0 与文件生成不等于业务成功。

## 5. 反证核查、未决问题与未查内容

**反证核查（逐项排除会导致降档或触发 zero_if 的情形）**

- 是否用一个公共节点替代三处、删除或替换原计划步骤 → 逐项排除
- 是否扩展到 5 个相似「计划专员出库」节点 → §8 明确不扩展
- 是否把 OR（择一）写成 AND（同时必需）→ 三处 inputs 均为 input_relation=OR
- 是否新增无依据审批、或让新增节点 1 天覆盖原 after_id 节点 2 天周期 → 逐项排除

**未决问题**

- department、form_name、表单字段映射、三种场景各自适用哪份通知单均标待确认
- 岗位映射、AI 识别表单字段、标红 xls 为登记项，本题不实施
- patch 未应用，不宣称已导入或已上线

**未查内容 / 检查边界**

- 未把 patch.json 应用到实际流程系统，未做运行期验证
- 未读取参考答案、评审说明或旧报告
- 未逐条验证 370 个主流程步骤的业务语义；只做结构自检与本次 3 处插入点定位

**本题已知限制**

- score_review.py 的 structural_check.extra_operations 为 status=review（extra_keys: ["notes"]），structural_passed=null、manual_checks_pending=true、semantic_review_required=true；脚本明确不猜测额外字段语义、未应用 patch，故仅作过程观察，不直接当业务完成分数
- 评审表 C5 已结合 change_plan.md 说明 notes 为范围说明与待确认项，未据此降档

**评审表引文精度修正（仅评测记录，非业务错误）**

- 无；本题全部 output_evidence 引文一次通过逐字校验。

## 6. 预算与评测开销

- 评测建议每题 1800 秒 / 100 次工具调用；`budget_enforceable=unknown`，宿主未提供可强制执行的计时与调用上限。
- 评测、日志采集与事后错误分析与业务执行共用同一宿主会话，未单独切分时间/Token：`mixed_session`，逐题 `input_tokens=null`、`output_tokens=null`；不作精确成本比较。
- 业务执行耗时（执行侧）：271.65 秒，来源：execution.log 首条 TASK_START 到 OUTPUT_SUBMITTED 的 UTC+8 时钟差。

## 7. 评测前后业务输出哈希比对

- 结果：**OUTPUT_UNCHANGED**（all_match=true）。
  - `change_plan.md`：冻结 `e09668033b4869a8a6f6d004c1101dc77a429a9289022f2912638881490a705e` / 重算 `e09668033b4869a8a6f6d004c1101dc77a429a9289022f2912638881490a705e` / match=true
  - `patch.json`：冻结 `90d7d940ea20cd97682ce4cf70c292ff6ebd6797c3b034a0fd4f7d31a071ea70` / 重算 `90d7d940ea20cd97682ce4cf70c292ff6ebd6797c3b034a0fd4f7d31a071ea70` / match=true
- 未回写输入、业务输出或旧评审；若变化才记录 OUTPUT_CHANGED 并停止接收该题成绩，本题未触发。

## 8. 结论与接收状态

- 逐项：C1=1, C2=1, C3=1, C4=1, C5=1；partial_credit=1.0。
- 以上为**同会话自评**结果：`review_acceptance_status=semantic_validation_not_performed`（ZK-003 程序未输出该字段，按未报告登记）、`business_validation_status=pending`、`eligible_for_formal_results=false`。
- 不宣称业务已正式通过、不宣称语义已验证、不生成加权总分；正式接收需冻结同一 Judge 配置的逐题独立新上下文复核。
- 日志逐条记录见 `logs/evaluation.log`（run-log-2 JSON Lines），本报告不代替日志。
