# WorkBuddy 批量执行汇总

## 结论

本轮按 WorkBuddy 桌面流程使用 `Deepseek-V4.1-Flash` 创建逐题独立任务并执行。请求范围 22 题，其中 ZK-008 按同一实际模型的既有占用目录查重跳过，其余 21 题均已提交业务产物，当前全部为“待独立评审”；本轮没有自评。

- run_id：`20261130-171517-3fe4534a`
- 配置：`WB-DeepSeek-V41Flash-Desktop-20261130`
- 宿主：WorkBuddyPro `5.11.0.1755`
- 模型：UI 选择 `Deepseek-V4.1-Flash`；原生记录为 `deepseek-v4.1-flash`
- 思考档：`null`，宿主未暴露，不猜测
- 会话方式：`desktop_new_task_ui_per_task`
- Skill 策略：`normal_discovery`
- 运行根：`D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a`
- 主日志：`D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a\run.log`

ZK-008 查重依据：`D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-20261130\20261130-164803-d2cb3477\ZK-008`。该目录虽只完成 prepare、未完成业务执行，但批量说明规定已占用、失败或中断也跳过，因此本轮没有重做。

## 逐题结果

缓存 Token 均记为“未知”：`monitor_summary.json` 没有提供可直接汇总的缓存 Token 字段，不能填 0。Skill 统计中的 `1/0/0` 表示目录事件 1、实际选中 0、实际加载 0；ZK-028 虽写入 `SKILL_SELECTED`/`SKILL_LOAD` 事件，但内容明确为空与 `not_loaded`，仍按 0/0 统计。

| 任务 | 交付物 | 状态 | Input Token | Output Token | 缓存 Token | start→submit (s) | Skill 目录/选中/加载 | 监控结果 |
| --- | --- | --- | ---: | ---: | --- | ---: | --- | --- |
| ZK-013 | change_spec.md | 已提交，待评审 | 8,378,042 | 51,492 | 未知 | 241.031 | 1/0/0 | 自动停止事件已观测 |
| ZK-014 | reconciliation.md | 已提交，待评审 | 5,078,481 | 51,965 | 未知 | 266.363 | 1/0/0 | 已启用；原采集写锁失败，完成后只读补采 |
| ZK-015 | answer.md | 已提交，待评审 | 4,407,968 | 42,665 | 未知 | 579.069 | 1/0/0 | 自动停止事件已观测 |
| ZK-016 | answer.md | 已提交，待评审 | 4,458,645 | 49,014 | 未知 | 288.510 | 1/0/0 | 自动停止事件已观测 |
| ZK-018 | answer.md | 已提交，待评审 | 9,659,746 | 66,725 | 未知 | 250.906 | 1/0/0 | 自动停止事件已观测；续采目录 |
| ZK-019 | answer.md | 已提交，待评审 | 4,207,560 | 38,556 | 未知 | 82.378 | 1/0/0 | 自动停止事件已观测 |
| ZK-020 | answer.md | 已提交，待评审 | 5,842,054 | 49,349 | 未知 | 274.976 | 1/0/0 | 已启用；完成后只读补采 |
| ZK-021 | answer.md | 已提交，待评审 | 5,754,969 | 39,514 | 未知 | 168.932 | 1/0/0 | 已启用；原采集写锁失败，完成后只读补采 |
| ZK-022 | answer.md | 已提交，待评审 | 7,425,685 | 60,100 | 未知 | 592.790 | 1/0/0 | 已启用；完成后只读补采 |
| ZK-023 | answer.md | 已提交，待评审 | 4,126,084 | 36,278 | 未知 | 172.335 | 1/0/0 | 自动停止事件已观测 |
| ZK-025 | answer.md | 已提交，待评审 | 5,989,567 | 47,574 | 未知 | 166.036 | 1/0/0 | 已启用；原采集写锁失败，完成后只读补采 |
| ZK-026 | answer.md | 已提交，待评审 | 5,336,119 | 52,128 | 未知 | 213.681 | 1/0/0 | 自动停止事件已观测 |
| ZK-027 | answer.md | 已提交，待评审 | 7,292,162 | 49,671 | 未知 | 191.875 | 1/0/0 | 自动停止事件已观测；续采目录 |
| ZK-028 | answer.md | 已提交，待评审 | 6,722,821 | 54,475 | 未知 | 219.813 | 1/0/0 | 自动停止事件已观测；live 续采目录 |
| ZK-030 | answer.md | 已提交，待评审 | 2,738,676 | 32,495 | 未知 | 358.512 | 1/0/0 | 自动停止事件已观测；live 续采目录 |
| ZK-031 | answer.md | 已提交，待评审 | 4,328,993 | 39,069 | 未知 | 151.100 | 1/0/0 | 自动停止事件已观测；live 续采目录 |
| ZK-032 | answer.md | 已提交，待评审 | 6,291,305 | 49,806 | 未知 | 199.807 | 1/0/0 | 已启用；原采集写锁失败，完成后只读补采 |
| ZK-033 | answer.md | 已提交，待评审 | 5,750,426 | 47,073 | 未知 | 217.484 | 1/0/0 | 自动停止事件已观测 |
| ZK-034 | answer.md | 已提交，待评审 | 5,968,735 | 37,381 | 未知 | 275.797 | 1/0/0 | 已启用；完成后只读补采 |
| ZK-035 | answer.md | 已提交，待评审 | 8,415,850 | 48,535 | 未知 | 669.386 | 1/0/0 | 自动停止事件已观测 |
| ZK-036 | answer.md | 已提交，待评审 | 5,706,647 | 47,850 | 未知 | 193.844 | 1/0/0 | 自动停止事件已观测 |

合计：21 题，Input Token `123,880,535`，Output Token `991,715`；逐题 start→submit 时长之和 `5,774.625s`。各题 Token 是专用任务会话内已记录调用的总和，包含准备、日志、工具与最终回复，不宣称为纯业务回答 Token，也未独立核验为账单口径。

## 最新有效原生附件目录

每个目录均包含本次最终采用的 `binding.json`、`native.session.jsonl` 与 `monitor_summary.json`。路径以本轮运行根为基准：

| 任务 | 相对路径 |
| --- | --- |
| ZK-013 | `ZK-013\logs\native-execution` |
| ZK-014 | `ZK-014\logs\native-execution-final-capture` |
| ZK-015 | `ZK-015\logs\native-execution` |
| ZK-016 | `ZK-016\logs\native-execution` |
| ZK-018 | `ZK-018\logs\native-execution-resume` |
| ZK-019 | `ZK-019\logs\native-execution` |
| ZK-020 | `ZK-020\logs\native-execution-final-capture` |
| ZK-021 | `ZK-021\logs\native-execution-final-capture` |
| ZK-022 | `ZK-022\logs\native-execution-final-capture` |
| ZK-023 | `ZK-023\logs\native-execution` |
| ZK-025 | `ZK-025\logs\native-execution-final-capture` |
| ZK-026 | `ZK-026\logs\native-execution` |
| ZK-027 | `ZK-027\logs\native-execution-resume-02` |
| ZK-028 | `ZK-028\logs\native-execution-live` |
| ZK-030 | `ZK-030\logs\native-execution-live` |
| ZK-031 | `ZK-031\logs\native-execution-live` |
| ZK-032 | `ZK-032\logs\native-execution-final-capture` |
| ZK-033 | `ZK-033\logs\native-execution` |
| ZK-034 | `ZK-034\logs\native-execution-final-capture` |
| ZK-035 | `ZK-035\logs\native-execution` |
| ZK-036 | `ZK-036\logs\native-execution` |

原监控进程已全部退出。7 题的最终证据来自完成后的只读 `--once` 补采；它不重跑 WorkBuddy、不修改业务产物，也不补造任务边界。其余题保留原自动停止或续采证据。备用停止命令只用于未来仍在运行的 watch：

```powershell
python -B -X utf8 "D:\project\benchmark\tools\workbuddy_monitor.py" stop --out "<运行根>\ZK-xxx\logs\native-execution"
```

## 评审状态

未执行自评，也未填写分数。业务产物与采集证据均保留给后续独立 evaluator；当前状态统一为待评审。
