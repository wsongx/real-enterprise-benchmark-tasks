# Codex ZK-037～041 执行汇总

## 结论

ZK-037～041 已按当前 Codex 配置建立 5 个独立任务并全部完成、冻结提交。每题绑定独立 session/turn，完整采集九环节、原生 Token 与 start→submit 时间，自动停止全部成功；未执行自评或填写分数。

- run_id：`20261201-163540-23e2208a`
- 宿主：Codex Desktop `0.169.0-alpha.11.1`
- 模型／思考档：`gpt-5.6-sol / xhigh`
- config_id：`gpt-5.6-sol-xhigh`
- Skill 策略：`normal_discovery`
- 任务包：`D:\project\benchmark\tasks\real-enterprise-increment-20261130`
- 运行根：`D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261201-163540-23e2208a`
- 主日志：`D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261201-163540-23e2208a\run.log`

查重只检查了 Codex 运行元数据与题号目录：当前配置下五题均无既有记录，因此无跳过项。

## 逐题汇总

| 任务 | 产物 | Input Token | 缓存输入 | Output Token | 推理输出 | start→submit(s) | Skill | 自动停止 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| ZK-037 | migration_plan.md | 4,223,398 | 4,069,632 | 38,061 | 12,538 | 816.109 | spreadsheets | 成功 |
| ZK-038 | branch_spec.md | 2,549,957 | 2,453,632 | 27,685 | 8,368 | 664.328 | 未选择/未加载 | 成功 |
| ZK-039 | triage.md | 2,909,996 | 2,814,464 | 30,175 | 10,723 | 619.547 | documents | 成功 |
| ZK-040 | role_change_spec.md | 1,251,675 | 1,188,480 | 22,487 | 7,948 | 434.656 | 未选择/未加载 | 成功 |
| ZK-041 | semantic_review.md | 3,389,354 | 3,275,264 | 41,418 | 10,793 | 810.063 | pdf、documents | 成功 |

合计：Input `14,324,380`、缓存输入 `13,801,472`、Output `159,826`、推理输出 `50,370` Token；177 次可去重的原生 usage 调用；逐题 start→submit 时长之和 `3,344.703s`。

输入 Token 已包含缓存输入，输出 Token 已包含推理输出；两个细分字段不再重复相加。用量覆盖各专用任务 turn 内的准备、监控、日志、工具和最终回复，不宣称是纯业务答案 Token，也未独立核验为账单口径。

## 原生附件

每题最新有效目录均为运行根下：

| 任务 | 原生附件目录 |
| --- | --- |
| ZK-037 | `ZK-037\logs\native-execution` |
| ZK-038 | `ZK-038\logs\native-execution` |
| ZK-039 | `ZK-039\logs\native-execution` |
| ZK-040 | `ZK-040\logs\native-execution` |
| ZK-041 | `ZK-041\logs\native-execution` |

各目录包含 `binding.json`、`native.session.jsonl`、`monitor_summary.json` 与自动停止证据。所有 `codex_monitor.py` 进程均已退出。备用停止命令模板：

```powershell
python -B -X utf8 "D:\project\benchmark\tools\codex_monitor.py" stop --out "D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261201-163540-23e2208a\ZK-xxx\logs\native-execution"
```

## 评审状态

五题状态均为“已提交，待独立评审”。本轮不读取 evaluator，不自评，不填写评分。
