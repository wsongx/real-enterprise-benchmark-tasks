# run.log 结构检查说明（ZK-151）

检查命令：

```
python -B -X utf8 D:\project\benchmark\tools\benchmark_runlog.py check \
  --log <run_root>\run.log --out <本题>\logs\log_check.json
```

结果：`record_structure_valid=false`，`event_count=3772`。

## 结果解读

1. **envelope_errors 只有一条，且属检查器范围设定问题**：`Task IDs outside declared audit scope: ZK-128 … ZK-156`。检查器内置的 `expected_task_ids` 仍是旧六题包 `ZK-001…ZK-006`，本批 `real-enterprise-later01-workchains-v0.1` 的题号（ZK-128 起）不在其声明范围内，因此被判为越界。这是工具侧题号白名单未更新，不是本题记录缺字段或串题。
2. **ZK-151 未出现在 `tasks` 明细中**：同一原因，检查器按旧白名单枚举，未把 ZK-151 纳入逐题核算。
3. 因此本次 `record_structure_valid=false` **不能作为 ZK-151 记录不合格的结论**，也不能反过来当作通过；应视为"该检查器未覆盖本包题号，逐题结论未知"。

## 本题九环节的实际写入（按 seq）

| 环节 | 事件 | seq | 写入方 |
| --- | --- | --- | --- |
| 运行身份 | RUN_START / CONFIG_SNAPSHOT / TASK_START | 1 / 3064 / 3455 | 监控器、prepare、mark start |
| 任务输入 | INPUT_SNAPSHOT | 3065 | prepare |
| 技能发现 | SKILL_CATALOG | 3681 | 本会话追加 |
| 技能选择 | SKILL_SELECTED | 3682 | 本会话追加 |
| 技能加载 | SKILL_LOAD | 3683 | 本会话追加 |
| 配套资源 | RESOURCE_STATUS（not_applicable） | 3688 | 本会话追加 |
| 业务执行 | MATERIAL_READ / CLAIM_RECORDED | 3693 / 3694 | 本会话追加 |
| 成果与验收 | OUTPUT_SUBMITTED / TASK_END | 3719 / 3752 | mark submit / 本会话追加 |
| 用量 | NATIVE_USAGE_SUMMARY / TASK_METRICS | 3902 / 3903 | 监控器自动停止时写入 |

补充（2026-12-09 21:33 落盘后回填）：监控器以 `--stop-after-response` 自动停止，`monitor_status=stopped`、`task_attribution_accepted=true`。TASK_METRICS 记 execution 的 `input_tokens=3186840`、`output_tokens=18943`、`elapsed_seconds=56.85`（起点 TASK_START seq 3455，终点 OUTPUT_SUBMITTED seq 3719），scope 均为 `task_execution`。

口径提示：该 Token 为**专用会话已记录调用**，按协议包含准备监控、写日志与最终回复，不等于"首次读题至冻结提交"的纯业务 Token；`session_completion_verified` 保持 `false`，未核对账单。evaluation 各指标为 `null`，原因：本题尚未评分。

## 未做的事

- 未修改检查器、题面、材料或评分规则。
- 未读取 evaluator、参考答案、其他题产物。
- 未自评打分。
