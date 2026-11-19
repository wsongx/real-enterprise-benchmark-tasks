# ZK-003 内审整改交接（v0.2.6）

本题联合两场会议、群聊交付与反馈、四份实际清单，要求接手者判断推进状态，形成整改规范、至少两个真实原行样例及资料接收核查安排。当前为开发评测题，业务核验仍为pending。

- 被测Agent只接收[agent/](agent/)中的任务及材料，入口为[task.md](agent/task.md)。
- 评测侧使用[rubric.json](evaluator/rubric.json)及[评审执行规程](evaluator/评审执行规程.md)。先保存独立初评，再读取包含历史结论的校准资料。
- 评审流程版本为`zk003-review-audit-1`。`review_audit.py init`生成空白评分表和逐项核对记录；`check`校验记录并调用原汇总工具，不能自动判断语义正确性。

从本题目录运行评审工具测试：

```text
python -B -m unittest discover -s evaluator/tests -p test_review_audit.py -v
```

仓库仅发布六个任务目录，未包含维护者工作区的运行、复核报告和共用研究文档。旧说明中指向这些记录的链接保留为来源线索，不是完成本题或独立初评必须读取的材料。历史运行兼容性测试在相应本地记录缺失时跳过，其余记录契约测试可独立运行。
