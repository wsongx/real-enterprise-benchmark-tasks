# 执行汇总（WorkBuddy / run_id 20261120-203910）

- Agent 名称：**WorkBuddy**（取自本次会话启动消息，未使用其他产品名）
- 宿主：WorkBuddy Desktop 会话（`harness_version` 未知，宿主未声明版本号）
- 模型：`effective_model = DeepSeek-V4.1-Flash`（**仅来自宿主会话首部的产品声明，未经 API 核验**）；`model_selection = not_provided`；`reasoning_effort = 未知`
- 任务源：`D:/project/benchmark/tasks/real-enterprise-v0.1`（只读，未修改任何题目、rubric 或评分脚本）
- 执行根：`D:/project/benchmark测试/执行/WorkBuddy/20261120-203910`
- 全程时间：`2026-11-20T20:39:10+08:00` → `2026-11-20T20:55:29+08:00`（约 16 分 19 秒，主机文件系统时钟）
- 顺序：ZK-001 → ZK-002 → ZK-003 → ZK-004 → ZK-005 → ZK-006，**六题业务产物全部完成并冻结后**才进入评测（冻结清单 `output_hashes_freeze.json`）

## 1. 六题状态

| 任务 | 标题 | 产物 | 字节 | SHA-256（前16位） | 格式检查 | 状态 |
|---|---|---|---|---|---|---|
| ZK-001 | 确定销售内勤SOP依据与合同编号生成时点 | `answer.md` | 17,026 | `a787091473101725` | 无校验脚本 | 已提交（待评测） |
| ZK-002 | 补齐生产流程中的线上库管交接步骤 | `change_plan.md`、`patch.json` | 11,842 / 11,253 | `01c3749c07de2d71` / `7bfb09b75b78aab9` | 自写结构检查（见 §5） | 已提交（待评测） |
| ZK-003 | 综合会议、群聊与交付表完成内审整改交接 | `revision_spec.md` | 35,336 | `1f65660c0d761f17` | 无校验脚本 | 已提交（待评测） |
| ZK-004 | 从打印空白反馈形成故障判断与复验方案 | `triage.md` | 23,384 | `1172731ebeeb93f8` | 无校验脚本 | 已提交（待评测） |
| ZK-005 | 从会议演示还原随货检验资料的交付SOP | `sop.md`、`evidence.json` | 26,998 / 11,192 | `ed389ef9bc7fdf0e` / `12cb67a2cb740bb2` | `check_submission.py` passed=true | 已提交（待评测） |
| ZK-006 | 核查一笔入库事项的完成状态 | `assessment.md`、`evidence.json` | 15,500 / 5,307 | `d3e64d55daf2e205` / `7e8b478b84d9c4ef` | `check_submission.py` passed=true | 已提交（待评测） |

完整哈希与冻结时刻见 `output_hashes_freeze.json`；各题另有 `run_record.json` 与 `logs/execution.log`。

**质量分：待评测。** 本表不给出任何分数，评测结论见 `D:/project/benchmark测试/评测/WorkBuddy/20261120-203910/evaluation_summary.md`。

## 2. 配置与运行条件（记录，非结论）

| 项 | 取值 | 来源 / 说明 |
|---|---|---|
| 上下文隔离 | `context_reused = true` | 六题在同一会话上下文内顺序执行；指令要求“优先新上下文，做不到则标注”，此处如实标注 |
| 文件系统强隔离 | `false` | 无沙箱，靠“只写本 run_id 目录”自律；已核验未写入任务源目录 |
| 工具权限 | 文件读写、Bash（Git Bash）、图像查看、ffmpeg/ffprobe、python 3.13 | 详见 `config.json` 的 `tools_available` / `permissions` |
| 预算 | 每题 1,800 s / 100 次工具调用 | 宿主无法强制中断，`budget_enforcement = unknown`；实测均远低于预算 |
| Skill 目录 | 运行时可见 69 项（user 35 / builtin 34） | 名称与 description 已登记；**版本与哈希宿主未提供，记为 null** |
| Skill 实际加载 | **0 项** | 每题写 `SKILL_STATUS`，说明“考虑过 / 为何未加载”，见 §6 |

## 3. 耗时与预算（按主机时钟）

| 任务 | 开始 (+08:00) | 结束 (+08:00) | 耗时 | 工具调用 | 预算占用 |
|---|---|---|---|---|---|
| ZK-001 | 20:39:10 | 20:41:46 | 156 s | 12 | 8.7% |
| ZK-002 | 20:41:46 | 20:43:21 | 95 s | 11 | 5.3% |
| ZK-003 | 20:43:21 | 20:48:01 | 280 s | 32 | 15.6% |
| ZK-004 | 20:48:01 | 20:50:38 | 157 s | 17 | 8.7% |
| ZK-005 | 20:50:38 | 20:53:01 | 143 s | 15 | 7.9% |
| ZK-006 | 20:53:01 | 20:55:29 | 148 s | 18 | 8.2% |
| 合计 | | | 979 s | 105 | — |

计时口径：输出文件与日志文件的 mtime，加上 `logs/execution.log` 内各事件的 `logged_at`；题间边界取“上一题结束 = 下一题开始”。
**已更正一处记录缺陷**：早期写入的 `started_at` / `elapsed_seconds` 是主观估计，且 ZK-002～ZK-005 记录的开始时刻晚于同文件 `logged_at` 与输出 mtime（自相矛盾）。已改为时钟差，原始值保留在 `*_original` / `*_estimate_pre_correction` 字段，并在每题日志尾部追加 `RECORD_CORRECTION`（level=WARN）说明改了什么、依据是什么。

## 4. 阻塞与人工干预

- **人工干预：无。** 全程未联系任何真人，未访问或写入任何线上系统/企业系统，未调用外部账号接口；所有材料均在 `input/` 内。
- **阻塞：无阻断性阻塞。** 六题均在预算内产出全部要求文件。
- 未取得而导致结论必须收窄的外部条件（已在各题产物中显式声明，不当作已验证事实）：

| 任务 | 缺失条件 | 处理方式 |
|---|---|---|
| ZK-001 | 合同编号是否在系统内另有单列时限 | 结论限定为“文件层面时点”，对系统侧不作断言 |
| ZK-002 | 步骤的 department 字段、表单字段、upload_status、ERP 边界 | 列入 `patch.json` 的 `notes.unconfirmed_fields` / `open_questions`，不臆造 |
| ZK-003 | 制度原文未提供；47 分钟会议视频未全片观看 | 制度维度判定保留为 N2/待核对；用转写定位后抽帧回查（47 帧 + 定点帧） |
| ZK-004 | 版本号、源码/服务快照、PDF 样本 | 全部写入“复验前提 P1–P7”，不把假设写成已定位原因 |
| ZK-005 | 打印软件界面、部分环节完整录屏 | 相关环节标“待确认”，RULE 只写材料支持的部分 |
| ZK-006 | 第二行生产批末尾四位、ERP 单号画面 | 标“待核实”；ERP 单号仅作讲解来源，不作已核验 |

## 5. 环境限制与替代做法（影响可复现性，需记录）

- `jsonschema` 模块不可用（ZK-002）：改为自写结构检查（必填键、oneOf 分支、类型、引用完整性、语义比对），输出存 `ZK-002/logs/validation_output.txt`，并在 `change_plan.md` §6 分“格式/结构/引用/语义”四类报告，标注需人工复核。
- `PIL` 不可用（ZK-003/ZK-005/ZK-006）：全部裁切、缩放、拼图改由 `ffmpeg -vf crop/scale/tile` 完成。
- `ffmpeg` 该构建不支持 `-pattern_type glob`（ZK-003）：改用 `-start_number` 顺序读帧拼 4×4 联系表。
- 视频一律**未全片逐帧观看**，采用“转写定位 → 定点抽帧 → 全分辨率复核”的取证路径；每帧的来源时刻与区域均写入产物与日志。

## 6. Skill 使用情况（指令要求：正常使用宿主机制，但不强制）

- 运行时登记 69 项，`config.json` 有完整清单（名称/description；版本、哈希为 null，宿主未暴露）。
- **实际加载 0 项。** 每题 `SKILL_STATUS` 记录了“考虑过哪些、为何未加载”，例如：
  - ZK-002 考虑 `workbuddy-sheetagent`（流程表为 JSON 而非表格文件，直接读写更可控）；
  - ZK-003/ZK-005/ZK-006 考虑 `workbuddy-sheetagent` / `workbuddy-pdf` / `buddy-multimodal-generation`（材料为 xlsx/mp4/图片，需要的是**读取取证**而非生成；宿主 Skill 面向生成与编辑，抽帧用本机 ffmpeg 更直接）；
  - 六题交付物均为 `.md` / `.json` 文本，无 PPT/Word/脑图需求。
- 未加载不等于未评估：判断依据写入日志，便于复核“该用而未用”的情况。

## 7. 产物与日志清单

```
D:/project/benchmark测试/执行/WorkBuddy/20261120-203910/
├─ config.json                  宿主/模型/权限/Skill 目录/预算/未知项说明
├─ source_manifest.json         六题输入文件清单+哈希，与源目录逐一校验一致
├─ output_hashes_freeze.json    评测前冻结的六题产物哈希
├─ execution_summary.md         本文件
├─ logs/
│  ├─ session.log               RUN_START / CONFIG_SNAPSHOT / SKILL_CATALOG / 哈希冻结
│  └─ tools/wb_log.py           run-log-2 JSONL 追加器
└─ ZK-00N/
   ├─ input/                    由 prepare_task.py 导出的 agent 目录（只读快照）
   ├─ output/                   交付物（已冻结）
   ├─ logs/execution.log        每题 run-log-2 事件流
   ├─ logs/frames|*_stats.txt   取证中间件（ZK-003/005/006）
   └─ run_record.json           按模板填写，log_format_version=run-log-2
```

日志协议：`run-log-2`，UTF-8，一行一个完整 JSON，`seq` 为行号；`event_at` 与 `logged_at` 分离；`record_source` 逐条标注（本 run 全部为 `agent_observed`，计数与耗时另注 `*_source`）。六题日志行数 22/20/30/18/23/27，均通过“必填 12 字段齐全 + seq 连续”校验。

## 8. 后续（评测已在冻结后进行，本文件不收录分数）

评测已在六题冻结后完成，结果另存 `D:/project/benchmark测试/评测/WorkBuddy/20261120-203910/evaluation_summary.md`；本文件的“质量分”按约定保持为**待评测**，不在此重复或改写分数，避免出现两套互相矛盾的数字。

评测要点：因六题在同一会话内完成，**全部标注 `evaluation_mode = self_review`**；ZK-003 按指令只使用 `review_template.json` + `score_review.py`，未填 `independent_first_pass`，未使用 `review_audit.py` 的独立初评通道；评测前后 9 个交付文件哈希逐一比对一致（无 `OUTPUT_CHANGED`）；六题 `business_validation` 全部保持 `pending`。
