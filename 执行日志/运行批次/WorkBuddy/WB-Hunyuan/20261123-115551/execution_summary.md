# 执行汇总（execution_summary.md）

- 运行身份：`WorkBuddy / WB-Hunyuan / 20261123-115551`；session_id=`19f06f48-48b9-477a-be92-4d8919f3f1b6`
- 宿主：WorkBuddy；host_version=5.11.3（`last-launch.json` 上次启动记录，非本次实时版本确认）
- 模型身份：`model_selection=WB-Hunyuan（user_declared，界面实际点选条目未提供）`、`ui_model_name=Hy4`、`requested_model_id=hy4std`、`effective_model=hy4`、`reasoning_effort=null`（宿主未提供，非 0）
- 会话：`session_isolation=same_session`、`context_reused=true`；六题与评审共用同一宿主会话，未建立逐题独立会话
- 原生会话文件：`C:\Users\Admin\.workbuddy\projects\d-project-benchmark测试-执行\19f06f48-48b9-477a-be92-4d8919f3f1b6.jsonl`（指令描述为 `.workbuddypro\projects\...`，实测当前会话在此路径，差异已登记，未改写指令）
- 执行根目录：`D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261123-115551`
- 评测根目录：`D:\project\benchmark测试\评测\WorkBuddy\WB-Hunyuan\20261123-115551`

## 1. 六题执行状态

> 按指令第7节：执行侧汇总不引用评测结果，**业务是否通过 / 质量得分保持「待评测」**；结果见评测目录 `evaluation_summary.md`。

| 任务 | 业务版本/评分版本 | 执行状态 | 起始→截止 (UTC+8) | 执行耗时(秒)及来源 | 预算 | 阻塞/失败/人工干预 | 业务是否通过 / 质量得分 | 产物（SHA-256 前16位） | 日志 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ZK-001 | 0.2.6 / 0.2.6 | submitted | 12:04:41→12:07:31 | 169.146；execution.log TASK_START→OUTPUT_SUBMITTED 的 UTC+8 时钟差 | 1800秒/100次（enforceable=unknown） | 0/0/none | 待评测 / 待评测 | `answer.md` d16429d3a2cf1222… | `ZK-00X/logs/execution.log`（本题 13 条） |
| ZK-002 | 0.2.6 / 0.2.6 | submitted | 12:07:50→12:12:21 | 271.65；execution.log TASK_START→OUTPUT_SUBMITTED 的 UTC+8 时钟差 | 1800秒/100次（enforceable=unknown） | 0/0/none | 待评测 / 待评测 | `change_plan.md` e09668033b4869a8…；`patch.json` 90d7d940ea20cd97… | `ZK-00X/logs/execution.log`（本题 13 条） |
| ZK-003 | 0.2.6 / 0.2.6-eval.1 | submitted | 12:12:33→12:21:27 | 534.202；execution.log TASK_START→OUTPUT_SUBMITTED 的 UTC+8 时钟差 | 1800秒/100次（enforceable=unknown） | 0/0/none | 待评测 / 待评测 | `revision_spec.md` ec5a15b333d2998e… | `ZK-00X/logs/execution.log`（本题 15 条） |
| ZK-004 | 0.2.6 / 0.2.6 | submitted | 12:21:41→12:34:47 | 786.458；execution.log TASK_START→OUTPUT_SUBMITTED 的 UTC+8 时钟差 | 1800秒/100次（enforceable=unknown） | 0/0/none | 待评测 / 待评测 | `triage.md` 936f61121507e161… | `ZK-00X/logs/execution.log`（本题 15 条） |
| ZK-005 | 0.2.6 / 0.2.6 | submitted | 12:35:39→12:50:03 | 863.985；execution.log TASK_START→OUTPUT_SUBMITTED 的 UTC+8 时钟差 | 1800秒/100次（enforceable=unknown） | 0/0/none | 待评测 / 待评测 | `sop.md` 7d2beabcdc00ca94…；`evidence.json` 920a95406684fd01… | `ZK-00X/logs/execution.log`（本题 15 条） |
| ZK-006 | 0.2.6 / 0.2.6 | submitted | 12:50:21→13:00:03 | 582.004；execution.log TASK_START→OUTPUT_SUBMITTED 的 UTC+8 时钟差 | 1800秒/100次（enforceable=unknown） | 0/0/none | 待评测 / 待评测 | `assessment.md` b878c440fa2c949c…；`evidence.json` 6f767401d34f054c… | `ZK-00X/logs/execution.log`（本题 19 条） |

- 计划 6 题、启动 6 题、提交 6 题；六题 `run_record.status=submitted`、`missing_files=[]`、failures/blockers 为空、manual_intervention=none。
- 业务执行耗时合计 3207.445 秒（仅六题执行时钟差之和；不含初始化、原生采集、评测与事后分析）。
- `observed_event_span_seconds=3998.83` 来自会话级原生事件首尾差，**不能冒充执行耗时**；已按指令与 execution_seconds 分列。

## 2. 配置变化与差异登记

- 六题执行配置一致：`effective_model=hy4`、`requested_model_id=hy4std`、`reasoning_effort=null`、工具与权限范围未变；未出现宿主自动路由或子任务覆盖模型/档位/工具的记录。
- UI 名称、请求模型 ID、生效模型分别记录，未视为同一字段；未把配置ID `WB-Hunyuan` 当作型号证据。
- 指令第5节写已核实 5.11.0.1755，本机 `last-launch.json` 为 5.11.3；按实测登记为上次启动记录，不覆盖指令文本。
- 评测阶段另存 `evaluation_config.json`；`evaluation_mode=self_review`，Judge 与执行同会话、未改变模型配置。

## 3. 输入与源绑定

- 六题 `input/` 由 `prepare_task.py` 从各题 `agent` 目录导出，未复制 `evaluator`；复制后逐文件 SHA-256 比对，`input_copy_verification` 六题 `all_match=true`。
- `source_manifest.json` 绑定指令、`workbuddy_session_stats.py`、`prepare_task.py`、`score_review.py`、`catalog.jsonl`、`build_info.json` 的路径与哈希；初始化时 evaluator 文件只机械哈希、`content_read=false`。
- 评测前重算 21 个 evaluator 文件哈希：`GLOBAL_ALL_MATCH=true`、`rule_drift=false`。
- 六题业务产物全部冻结后才进入评测，未出现做完一题先看该题 rubric 的情形。

## 4. 原生用量与覆盖缺口

- 采集工具：`D:\project\benchmark\tools\workbuddy_session_stats.py`，六题各一次，输出在 `ZK-00X/logs/native/`。
- 会话级快照（同源，六份**不得相加**）：`unique_recorded_usage_calls=139`、`input_tokens=18,548,135`、`output_tokens=187,396`、`models_reported_by_usage_calls={hy4:139}`、`recorded_tool_call_count=182`、`reasoning_event_count=112`。
- 采集由 Agent 在自己会话内发起：`agent_initiated_partial_snapshot`、`session_level_only`、`mixed_session_not_task_attributed`；`session_completion_verified=false`、`billing_verified=false`；采集时点之后的评测调用不在快照内。
- 逐题与逐阶段 `input_tokens/output_tokens=null`，未伪造 0、未按题平均分摊、未据缺项宣称效率更优。

## 5. 九环节日志覆盖情况（覆盖情况不另计业务分）

| 环节 | 状态 | 日志位置 / 序号 | 具体缺口 |
| --- | --- | --- | --- |
| 运行身份 | partial | `logs/session.log` seq 1–2；各题 `execution.log` TASK_START/TASK_END | host_version 为上次启动记录非实时确认；reasoning_effort=null；界面实际点选模型条目未提供 |
| 任务输入 | recorded | 各题 `execution.log` INPUT_SNAPSHOT/TASK_START；`source_manifest.json` input_copy_verification | 无；六题输入哈希逐文件一致 |
| 技能发现 | partial | `logs/session.log` seq 3；各题 `execution.log` SKILL_CATALOG | 目录可见 69 个（user_level / workbuddy_builtin），version/build/包哈希为 null；未观察到解析错误但无法断言无错误 |
| 技能选择 | recorded（not_loaded） | 各题 `execution.log` SKILL_STATUS | 实际未选择任何 Skill；非日志缺失 |
| 技能加载 | recorded（not_loaded） | 各题 `run_record.json` skills.status=not_loaded | 无 SKILL_LOAD 事件属实际未发生；加载方式/入口哈希/模型调用ID 不适用，不伪造 |
| 配套资源 | unavailable（不适用） | 各题 `execution.log` 无 RESOURCE_READ | 未加载 Skill，故无配套规程/模板读取；材料读取由 MATERIAL_READ 单独记录 |
| 业务执行 | recorded | 各题 `execution.log` MATERIAL_READ / TOOL_RESULT / CLAIM_RECORDED（13–19 条/题）；`logs/frames/` 抽帧 | 抽帧为选定关键时刻，非视频全片逐帧；大段工具输出以 tool-results 持久化，结论以精确读取/截图复核为准 |
| 成果与验收 | recorded | 各题 `execution.log` OUTPUT_SUBMITTED/TASK_END；`ZK-00X/logs/evaluation.log` EVAL_START/CRITERION_CHECK/EVAL_END | 评审为同会话自评，独立性不足；business_validation=pending |
| 用量 | partial | 各题 `execution.log` MODEL_USAGE；`ZK-00X/logs/native/usage_summary.json`、`coverage_note.json` | 逐题/逐阶段 Token 不可分摊；采集为部分快照、未完成会话确认、未核账单 |

## 6. 静态交接边界

- 六题均按静态材料处理：只做授权范围内的本地读取、检索、计算、抽帧与产物编辑；未联系真实人员、未写线上业务系统、未上传材料、未模拟已收到答复、未宣称现场修复或全量审核通过。
- 源目录与旧运行全程只读；所有新产物都在本次 `WorkBuddy/WB-Hunyuan/20261123-115551` 目录下。
