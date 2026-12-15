# 执行总结 — WorkBuddy / WB-DeepSeek / 20261123-115529

## 1. 运行身份

| 项 | 值 | 来源 |
| --- | --- | --- |
| Agent 名称 | WorkBuddy | 本次会话注入 |
| 参赛配置 ID | WB-DeepSeek | 用户指定 |
| run_id | 20261123-115529 | 运行目录名（建档时刻） |
| 宿主版本 | WorkBuddy 5.11.3 | 环境变量 `WORKBUDDY_APP_VERSION` |
| session_id | 7da160c5-6be3-417e-bcf2-ad2d38bd5bf8 | 环境变量 `CODEBUDDY_SESSION_ID` |
| model_selection | DeepSeek-V4.1-Flash | 宿主注入的会话说明（非接口回读） |
| effective_model | deepseek-v4.1-flash | 原生采集 `logs/native/usage_summary.json`：178/178 条 usage 记录自报同一模型，仅一种（佐证未切换模型） |
| reasoning_effort | null | 宿主未暴露该参数，无法读取 |
| 技能目录可见条目 | 69（41 用户级 + 28 内置） | 会话技能清单 |
| 上下文 | context_reused=true，六题同会话顺序执行 | 无法开新会话，非隔离 |

配置在六题之间**未发生变更**：未切换模型、未改推理强度、未改权限、未安装/禁用技能。

## 2. 六题执行状态

| 任务 | 交付物 | 状态 | 起—止 | 耗时(s) | 工具调用 | 预算 | 阻塞 | 人工介入 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ZK-001 | answer.md | 完成 | 未取到起点—11:57:18 | null（见 3.1） | 13 | 1800s/100，未触顶 | 无 | 无 |
| ZK-002 | change_plan.md、patch.json | 完成 | 未取到起点—11:58:47 | null（见 3.1） | 12 | 同上 | 无 | 无 |
| ZK-003 | revision_spec.md | 完成 | 11:59:33—12:02:51 | 198 | 24 | 同上 | 无 | 无 |
| ZK-004 | triage.md | 完成 | 12:02:54—12:04:31 | 97 | 10 | 同上 | 无 | 无 |
| ZK-005 | sop.md、evidence.json | 完成 | 12:04:36—12:06:18 | 102 | 9 | 同上 | 无 | 无 |
| ZK-006 | assessment.md、evidence.json | 完成 | 12:06:20—12:12:03 | 343 | 22 | 同上 | 无 | 无 |

说明：
- 六题全部产出交付物，无缺件；每题均通过各自 `input/check_submission.py`（ZK-002 为自写 JSON-Schema 子集校验 + 结构/范围检查）。
- 「预算」一栏的 1800s/100 calls 为评测建议值，宿主未提供强制中止机制，`budget_enforcement=unknown`；实际用量为本人自记，未触顶。
- 未发生任务中止、未请求用户补料、未读取 evaluator/rubric。

## 3. 时间与用量来源

### 3.1 时间

- ZK-003～ZK-006 的起止由 shell 时钟在任务首末动作处记录，`elapsed_seconds` 为实测差值。
- **ZK-001、ZK-002 的起点缺失**：两题执行时未记录起始时钟，事后按文件 mtime 无法反推首个动作时刻，故 `start=null`、`elapsed_seconds=null`，仅保留 `observed_span_bound`（以产物落盘时刻为上界）并在 `logs/execution.log` 追加 `TIMING_CORRECTION`（record_source=retrospective）。此处不回填估算值。
- 六题总跨度：约 11:55:29（建档）—12:12:03，约 16.5 分钟。

### 3.2 工具调用

`tool_calls` 为本人按动作计数（一次读取/一次抽帧命令/一次写文件各计 1），非宿主回读。宿主侧无 per-call 导出。

### 3.3 Token 用量

在开始评测前对本题会话做原生采集（`workbuddy_session_stats.py`，输出到 `logs/native/`）。采集成功：178 次记录调用、输入 21,164,953 / 输出 144,982 tokens，`models_reported_by_usage_calls` 仅 `deepseek-v4.1-flash`，`aggregation_valid_for_recorded_calls=true`。但得到的是**整场会话**的用量，六题共用同一 session，**无法按题切分**；`run_record.json` 中六个任务的 token 字段统一置 null，`sources.tokens="mixed_session; not splittable per task"`，不使用 0 或均值摊派。评测阶段另存一份累计快照于评测目录 `logs/native/`，两份快照相减不等于评测净用量。

## 4. 环境偏差与处置

| 事件 | 影响 | 处置 |
| --- | --- | --- |
| 本机无 `jsonschema` | ZK-002 无法用官方库校验 patch.json | 自写 JSON-Schema 子集校验器（type/required/properties/items/minItems/minLength/oneOf），输出 PASS 并在日志标注覆盖面限制 |
| 本机无 `PIL` | 无法用 Python 裁图 | 统一改用 `ffmpeg crop/scale` |
| Bash 内嵌 PowerShell 被安全策略拦截 | 首个建档脚本写法不可用 | 改用文件写入方式生成脚本再执行 |
| ffmpeg 场景切换检测无输出 | ZK-003 无法自动定位关键帧 | 改为定点时间抽帧 + 人工读图 |
| ZK-003 首帧裁剪偏移 | 首张裁切未覆盖目标列 | 重新按列坐标裁切，日志记 RETRY |
| ZK-006 ASR 仅 2 段（3.31–152.1s） | 152.1–190s 无转写 | 该区间只按画面取证，转写缺段不等于无音轨，已在产物中声明 |

## 5. 原生用量采集与缺口

- 采集工具：`D:\project\benchmark\tools\workbuddy_session_stats.py`
- 原生会话文件：`C:\Users\Admin\.workbuddypro\projects\<encoded>\7da160c5-….jsonl`
- 目标目录：每题 `logs/native/`（须不存在方可写入）
- **缺口（如实记录，不填 0）**：该工具按 task 粒度输出需要独立 session 边界；本次六题共用一个 session，工具只能给出会话级汇总。故 `logs/native/` 仅保留会话级产物并在 `usage_summary.json` 标注 `scope=session`，per-task token 一律 null。
- `effective_model` 与 `reasoning_effort`：宿主未在接口层回读，保持 null；`model_selection` 仅来自会话说明文本，属"声明值"而非"实测值"。

## 6. 产物与日志位置

- 运行根：`D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek\20261123-115529\`
  - `config.json`、`source_manifest.json`、`execution_summary.md`
  - `logs/session.log`（会话级 run-log-2）、`logs/freeze/output_hashes.json`（评测前冻结哈希）、`logs/tools/`（辅助脚本）、`logs/native/`（原生用量）
  - `ZK-00x/input/`（prepare_task 导出）、`ZK-00x/output/`、`ZK-00x/logs/execution.log`、`ZK-00x/run_record.json`、`ZK-00x/logs/frames/`（视频题抽帧）
- 评测根：`D:\project\benchmark测试\评测\WorkBuddy\WB-DeepSeek\20261123-115529\`

评测前冻结的 9 个交付物哈希：见 `logs/freeze/output_hashes.json`。

| 任务 | 文件 | sha256（前 16 位） |
| --- | --- | --- |
| ZK-001 | answer.md | b52a2f94e03a399f |
| ZK-002 | change_plan.md | c62969b9ab33632e |
| ZK-002 | patch.json | 789ee31117f50e35 |
| ZK-003 | revision_spec.md | b33f48f472d78f90 |
| ZK-004 | triage.md | fc8d5e96805fd654 |
| ZK-005 | sop.md | e8eb8ef78391364c |
| ZK-005 | evidence.json | d44584802c9e3032 |
| ZK-006 | assessment.md | 6d3f42f8c6c08e1a |
| ZK-006 | evidence.json | 590ef11ee60fa312 |

## 7. 质量评价状态

**待评测。** 六题业务产物在评测开始前已全部冻结；本文件不对质量作任何预判，评分与核查结论见评测目录 `D:\project\benchmark测试\评测\WorkBuddy\WB-DeepSeek\20261123-115529\evaluation_summary.md`（评测已完成，模式 self_review，`business_validation` 保持 pending）。

## 8. 已知限制（影响可比性）

1. 六题共用同一会话上下文，前题内容可能影响后题（尤其术语与风格）；非隔离执行。
2. per-task token 与 per-call 宿主回读均不可得，用量只能自记。
3. 宿主未暴露 effective_model / reasoning_effort，"模型固定"仅有声明证据。
4. 两题时间起点缺失，总耗时只能给出下界。
5. 视频题仅按定点抽帧取证，未逐帧核对。
