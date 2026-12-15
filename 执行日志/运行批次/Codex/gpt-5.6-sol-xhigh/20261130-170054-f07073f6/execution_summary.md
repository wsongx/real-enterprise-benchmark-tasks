# Codex 剩余 22 题执行汇总

## 批次身份

- `run_id`: `20261130-170054-f07073f6`
- `config_id`: `gpt-5.6-sol-xhigh`
- 实际宿主：Codex CLI `0.169.0-alpha.11.1`（原生 `session_meta.client_source=vscode`）
- 实际模型／思考：`gpt-5.6-sol` / `xhigh`
- 权限：`approval_policy=never`，`danger-full-access`，文件系统 unrestricted，网络 enabled
- Skill 策略：`normal_discovery`，每题可见目录 12 项；仅在题目触发时选择并加载
- 运行根：`D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6`
- 评测根：`D:\project\benchmark测试\评测\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6`
- 唯一主日志：`D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6\run.log`

## 范围与查重

启动前只检查了同宿主、实际模型、思考档、工具权限和 Skill 策略的 Codex 历史元数据、既有运行目录及题号占用；22 个目标题均未发现同配置已有或进行中的记录。没有读取旧答案、评分或其他题业务正文。

本批仅执行：ZK-008、013、014、015、016、018、019、020、021、022、023、025、026、027、028、030、031、032、033、034、035、036。

明确排除并未触碰：ZK-001～007、ZK-009～012、ZK-017、ZK-024、ZK-029。其中 ZK-007 的既有执行会话、产物与监控均未停止、重启或复用。

## 逐题结果

下表 Token 均来自每题最终 `monitor_summary.json`。输入已包含缓存输入，缓存列不得再次相加。时间为外部 `TASK_START → OUTPUT_SUBMITTED`；原生 Token 范围覆盖独立任务 turn 中已记录的响应（含准备、日志和最终回复等开销），不是账单级验证。

| 题号 | 状态 | 输入 Token | 输出 Token | 缓存输入 | start→submit 秒 | 工具调用 | Skill | 原生附件 |
|---|---|---:|---:|---:|---:|---:|---|---|
| ZK-008 | 已提交，待评审 | 5,831,899 | 42,667 | 5,714,816 | 734.125 | 56 | spreadsheets | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-008/logs/native-execution) |
| ZK-013 | 已提交，待评审 | 8,264,010 | 37,765 | 8,083,584 | 693.500 | 62 | documents | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-013/logs/native-execution) |
| ZK-014 | 已提交，待评审 | 3,886,328 | 39,677 | 3,753,984 | 650.844 | 37 | spreadsheets | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-014/logs/native-execution) |
| ZK-015 | 已提交，待评审 | 4,680,179 | 34,217 | 4,571,136 | 550.860 | 47 | spreadsheets | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-015/logs/native-execution) |
| ZK-016 | 已提交，待评审 | 4,210,274 | 38,117 | 4,065,408 | 570.187 | 47 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-016/logs/native-execution) |
| ZK-018 | 已提交，待评审 | 4,054,366 | 35,365 | 3,942,400 | 461.640 | 43 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-018/logs/native-execution) |
| ZK-019 | 已提交，待评审 | 1,470,332 | 26,164 | 1,413,632 | 286.063 | 25 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-019/logs/native-execution) |
| ZK-020 | 已提交，待评审 | 8,022,940 | 37,194 | 7,714,816 | 805.484 | 70 | spreadsheets | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-020/logs/native-execution) |
| ZK-021 | 已提交，待评审 | 1,326,656 | 24,290 | 1,263,488 | 276.407 | 23 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-021/logs/native-execution) |
| ZK-022 | 已提交，待评审 | 2,685,232 | 35,486 | 2,564,864 | 485.953 | 34 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-022/logs/native-execution) |
| ZK-023 | 已提交，待评审 | 2,351,729 | 28,708 | 2,281,728 | 292.063 | 30 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-023/logs/native-execution) |
| ZK-025 | 已提交，待评审 | 3,396,091 | 32,315 | 3,319,040 | 416.891 | 40 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-025/logs/native-execution) |
| ZK-026 | 已提交，待评审 | 3,659,666 | 32,421 | 3,545,472 | 488.703 | 41 | pdf | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-026/logs/native-execution) |
| ZK-027 | 已提交，待评审 | 3,603,107 | 29,909 | 3,456,000 | 519.719 | 36 | spreadsheets | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-027/logs/native-execution) |
| ZK-028 | 已提交，监控绑定纠正，待评审 | 11,557,247 | 45,157 | 11,378,944 | 842.313 | 78 | documents + pdf + spreadsheets | [native-execution-corrected](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-028/logs/native-execution-corrected) |
| ZK-030 | 已提交，待评审 | 2,746,916 | 32,001 | 2,671,744 | 607.875 | 37 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-030/logs/native-execution) |
| ZK-031 | 已提交，待评审 | 2,356,025 | 22,058 | 2,286,592 | 287.672 | 33 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-031/logs/native-execution) |
| ZK-032 | 已提交，待评审 | 4,147,948 | 29,834 | 4,039,168 | 539.250 | 42 | 无 | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-032/logs/native-execution) |
| ZK-033 | 已提交，待评审 | 7,119,526 | 37,353 | 6,952,192 | 653.766 | 56 | spreadsheets | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-033/logs/native-execution) |
| ZK-034 | 已提交，待评审 | 8,182,245 | 64,530 | 8,045,696 | 1,177.344 | 63 | documents | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-034/logs/native-execution) |
| ZK-035 | 已提交，待评审 | 7,403,342 | 41,023 | 7,228,288 | 858.203 | 53 | documents | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-035/logs/native-execution) |
| ZK-036 | 已提交，待评审 | 4,337,727 | 36,280 | 4,243,456 | 558.750 | 50 | documents | [native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-036/logs/native-execution) |

合计：输入 105,293,785、输出 782,531、缓存输入 102,536,448、推理输出 257,875 Token；1,003 次原生工具调用；start→submit 合计 12,757.612 秒。该时间是逐题边界之和，不是批次墙钟时长。

## 自动停止与附件核验

- 22/22 题均启用 `--stop-after-response`。
- 22/22 题最终信号均为 `task_complete_after_final_message_with_recorded_usage`。
- 22/22 monitor 均为 `stopped`，未发现残留 watcher。
- 22/22 输出文件存在，冻结提交 SHA-256 全部复核一致。
- 22/22 原生附件目录存在；未使用任何备用 stop。
- 完整备用命令模板：`python -B -X utf8 "D:\project\benchmark\tools\codex_monitor.py" stop --out "<原生附件绝对目录>"`

ZK-028 首次 watcher 误绑定到批次调度 session，错误 watcher 已停止，错误附件原样保留于 [ZK-028/logs/native-execution](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/ZK-028/logs/native-execution)。正确附件位于上表的 `native-execution-corrected`，对应 session `01a22c72-8679-7d01-b84a-95ee28fb59f7`、turn `01a22c72-873f-7152-8e0d-ed196791681d`。`TASK_START` 早于正确 binding，因此不宣称满足“正确 binding 先于 start”的顺序；该纠正已记录于 `run.log` seq 6556。

## 最终检查

- [final-plan-check.json](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/final-plan-check.json)：正确识别 22 题，envelope error 为空，22/22 均有九环节事件覆盖。`record_structure_valid=false` 是因为未进行独立评审，评分记录及评审 Token/时间按要求缺失；事件覆盖仅为 `reported_not_verified`，不代表语义正确。
- [final-log-check.json](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/final-log-check.json)：仓库通用检查器仍硬编码旧审计范围 ZK-001～006，因此将本批 22 题全部报为范围外。原始误报已保留，未修改检查器。
- 本批只执行、不自评；22 题统一为“待独立评审”。

更完整的 session/turn、推理 Token、usage 调用数、重试和工具错误计数见 [execution_summary.json](D:/project/benchmark测试/执行/Codex/gpt-5.6-sol-xhigh/20261130-170054-f07073f6/execution_summary.json)。
