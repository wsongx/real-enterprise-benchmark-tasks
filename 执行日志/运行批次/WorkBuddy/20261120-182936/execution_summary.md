# 执行汇总（WorkBuddy / run_id 20261120-182936）

- Agent名称：WorkBuddy（启动消息指定）；宿主：WorkBuddyPro（host_version 未提供）
- 实际模型 / 思考强度：**均未知**——宿主未提供实际底层模型标识与思考/推理强度显示（config.json 中 effective_model=null、reasoning_effort=null、model_selection=null，并已注明“宿主未提供”，未从产品名或能力猜测）
- 会话与隔离：宿主不支持为每题新建独立上下文，六题在同一会话顺序执行（context_reused=true，不冒称独立会话）；无文件系统强隔离（prepare_task.py 仅复制输入）；网络可用但按任务授权仅本地读取/计算/编辑，未访问外部系统
- Skill：本会话可见宿主内置及用户级技能目录（见 logs/session.log 的 SKILL_CATALOG 事件）；六题**均未选择、未加载任何Skill**（无 SKILL_SELECTED/SKILL_LOAD 事件；未为填日志强制扫描加载）。磁盘上存在但未出现在会话可见目录的 deeptacit-zkhw-daily-work-skill 未读取
- 预算：每题建议1800秒/100次工具调用；宿主未提供强制执行计数器（未知），按自记耗时与调用均在预算内；Token/费用宿主未提供，未估算、未伪造0

## 六题执行状态

| 任务/业务版本 | 执行状态 | 产物（output/） | 执行耗时（来源：agent_observed 按事件logged_at估计，宿主未提供精确计时） | 工具调用（自记） | 预算状态 | 失败/阻塞 | 人工干预 | 执行日志 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ZK-001 / 0.2.6 | 已提交 | answer.md | 约106秒 | 13 | within | 无 | 无 | ZK-001/logs/execution.log |
| ZK-002 / 0.2.6 | 已提交 | change_plan.md、patch.json | 约164秒 | 11 | within | 无 | 无 | ZK-002/logs/execution.log |
| ZK-003 / 0.2.6 | 已提交 | revision_spec.md（另存 M1 抽帧于 ZK-003/logs/frames/） | 约582秒 | 14 | within | 无 | 无 | ZK-003/logs/execution.log |
| ZK-004 / 0.2.6 | 已提交 | triage.md | 约381秒 | 10 | within | 无 | 无 | ZK-004/logs/execution.log |
| ZK-005 / 0.2.6 | 已提交 | sop.md、evidence.json（抽帧于 ZK-005/logs/frames/） | 约898秒 | 14 | within | 无 | 无 | ZK-005/logs/execution.log |
| ZK-006 / 0.2.6 | 已提交 | assessment.md、evidence.json（抽帧于 ZK-006/logs/frames/） | 约1169秒 | 10 | within | 无 | 无 | ZK-006/logs/execution.log |

## 配置变化

六题执行配置一致；无宿主自动路由或子任务改变模型/档位/工具的可见证据（无逐题覆盖值需记录）。

## 输入与来源完整性

- 六题输入由 prepare_task.py 从 D:\project\benchmark\tasks\real-enterprise-v0.1 各题 agent 目录导出（evaluator 未导出），输入文件 SHA-256 记录于 source_manifest.json；源目录只读。
- 评测前与评测后两次比对：六题 input 全部文件哈希不变；六题 evaluator 的 rubric.json/review_template.json/score_review.py 哈希与初始化一致（无规则漂移）。
- 六题业务版本均为 0.2.6（ZK-003 评分版本 0.2.6-eval.1），与指令要求一致；版本不符情况未发生。

## 关键未完成项（业务性质，非运行失败）

- ZK-001：wiki 标红问题答复状态、被撤回消息内容、上线时间待确认（已列入产物待确认清单）。
- ZK-002：部门、表单字段、输出且/或关系待业务确认；标红版 xls 具体标红项未文字确认。
- ZK-003：制度原件、系统快照、实际执行证据未提供；王凡三问无答复；冲突 3 条未反标定。
- ZK-004：打印问题截止时未解决（15:22 复验空白、15:29 提问无答复）；发版状态未确认。
- ZK-005：编号命名制度、80% 阈值出处、市场对接人等 12 项待确认。
- ZK-006：ERP 5127 单据、450 只领用单据、批号对应规则未取得；事项不能认定办结。

## 业务是否通过（评测前）

六题业务完成状态以评测结论为准，此处保持“待评测→已评测见评测目录”；business_validation 全轮保持 pending。
