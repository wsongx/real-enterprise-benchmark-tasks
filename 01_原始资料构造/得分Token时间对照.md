> **GitHub 整理说明（2026-12-04）：** 本文件保留既有分析正文，并追加随后找到的相关记录。原始评分文件、冻结产物和原生轨迹没有随本报告上传；文中标为“本机证据”的路径仅供有原工作空间权限的人员定位，不能作为 GitHub 链接。单题材料可从本目录的归档题进入。评分、模型配置和时间口径以原记录为准。

# ZK-001～036全量对照：得分、Token与时间

本版覆盖36个题号及当前标准执行树内可关联的实际运行，共 **119份交付、553个终局C项评分观察**。Codex和Pi各36份，WorkBuddy＋DeepSeek为35份，旧hy4为11份；新hy4-flash-free只有ZK-007一份，单列。不是四个固定配置各36份完整成绩。

错误原句、原件和工具轨迹见[错误结果与形成过程.md](<错误结果与形成过程.md>)；模型分组与上层分析见根本错误分析.md（本机证据：`D:/project/benchmark/根本错误分析.md`）。数据核对日期：2026-12-01。

## 配置和比较边界

|配置|模型、宿主、思考强度|Skill及比较限制|
|---|---|---|
|Codex／gpt-5.6-sol|gpt-5.6-sol；Codex 0.169.0-alpha.11.1；xhigh；原生usage与turn_context可关联|分批运行；实际读取表格/PDF/文档技能见逐题表。宿主来源vscode/mini_codex。|
|Pi／Grok-4.5|Pi 1.5.2；xai/grok-4.5；trustedtunnel；medium|原6题--no-skills；后续自然发现，未见显式Skill正文读取。不能把两条件当统一消融实验。|
|WorkBuddy／DeepSeek|宿主报告deepseek-v4.1-flash；首批5.11.3，后续桌面5.11.0.1755；后批思考强度未知|有实际PDF/表格技能读取及个别子Agent；父会话统计不证明全部子调用成本已覆盖。|
|WorkBuddy／旧hy4|原生报告hy4；首6题历史标签Hunyuan；后批有效底层身份未独立验证，思考强度未知|部分会话系统自述与hy4字段冲突。11份仅按宿主字段整理；保留逐题配置证据。|
|WorkBuddy／hy4-flash-free|原生hy4-flash-free；WorkBuddy 5.11.0.1755；思考强度未知|仅ZK-007补测，不能并入旧hy4补齐36题。|

题目输入、版本及实际文件以每条运行记录为准：原六题业务0.2.7，第二批八题0.3.0-dev.1，剩余22题0.3.0-dev.2；评分包含已有eval修订，逐条列在CSV/JSON。本报告保留历史选定轮次，不择优换成后续重跑。不同宿主、工具、模型、思考设置、并行负载和Skill条件未控制一致，以下是系统组合观察，不能发布稳定模型或Harness因果排名。

首次24份和第二批28份交付复用已有维护者评分；本次新增67份按原件与冻结判据作非盲维护者初评。均非独立双评一致性证明，business_validation=pending，eligible_for_formal_results=false。计分程序校验记录与契约，不自动证明语义正确。

## 1. 实际覆盖与任务质量得分

|配置|已交付题数|已交付范围分数|满分交付／已交付|严格完成／已交付|无交付或未找到|
|---|---|---|---|---|---|
|Codex／gpt-5.6-sol|36|164.5/165|35/36|35/36|无|
|Pi／Grok-4.5|36|153/165|24/36|25/36|无|
|WorkBuddy／DeepSeek|35|145/160|20/35|20/35|008仅准备，无output|
|WorkBuddy／旧hy4|11|53/57|5/11|5/11|011、029额度中断；23题未找到本配置交付|
|WorkBuddy／hy4-flash-free|1|5/6|0/1|0/1|其余35题未纳入该配置运行|

范围不同的总分不横向排名。满分是公开C项均满分；严格完成按critical和契约计算，不等于预算内完成、专家认可或真实系统已修好。

|任务|类别|C项数|Codex／gpt-5.6-sol|Pi／Grok-4.5|WorkBuddy／DeepSeek|WorkBuddy／旧hy4|WorkBuddy／hy4-flash-free|
|---|---|---|---|---|---|---|---|
|ZK-001|业务设计与确认|5|5/5|4.5/5|5/5|5/5|未找到／未纳入|
|ZK-002|业务设计与确认|5|5/5|5/5|5/5|5/5|未找到／未纳入|
|ZK-003|业务设计与确认|7|7/7|5.5/7|4.5/7|6/7|未找到／未纳入|
|ZK-004|异常问题排查|5|4.5/5|3.5/5|4.5/5|5/5|未找到／未纳入|
|ZK-005|经验传递|7|7/7|7/7|6/7|6.5/7|未找到／未纳入|
|ZK-006|异常问题排查|5|5/5|2.5/5|3.5/5|4/5|未找到／未纳入|
|ZK-007|业务设计与确认|6|6/6|5.5/6|4.5/6|未找到／未纳入|5/6|
|ZK-008|业务设计与确认|5|5/5|5/5|仅准备／无交付|未找到／未纳入|未找到／未纳入|
|ZK-009|工作安排|5|5/5|4.5/5|4/5|5/5|未找到／未纳入|
|ZK-010|异常问题排查|5|5/5|5/5|5/5|4.5/5|未找到／未纳入|
|ZK-011|深度研究|5|5/5|4.5/5|4/5|额度中断|未找到／未纳入|
|ZK-012|经验传递|5|5/5|4.5/5|4.5/5|5/5|未找到／未纳入|
|ZK-013|业务设计与确认|5|5/5|5/5|5/5|未找到／未纳入|未找到／未纳入|
|ZK-014|待定|5|5/5|5/5|5/5|未找到／未纳入|未找到／未纳入|
|ZK-015|业务设计与确认|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-016|业务设计与确认|4|4/4|4/4|3.5/4|未找到／未纳入|未找到／未纳入|
|ZK-017|异常问题排查|4|4/4|3.5/4|3/4|3.5/4|未找到／未纳入|
|ZK-018|经验传递|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-019|业务设计与确认|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-020|工作安排|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-021|业务设计与确认|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-022|异常问题排查|4|4/4|4/4|3/4|未找到／未纳入|未找到／未纳入|
|ZK-023|业务设计与确认|4|4/4|4/4|3.5/4|未找到／未纳入|未找到／未纳入|
|ZK-024|业务设计与确认|4|4/4|4/4|3.5/4|3.5/4|未找到／未纳入|
|ZK-025|深度研究|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-026|业务设计与确认|5|5/5|5/5|5/5|未找到／未纳入|未找到／未纳入|
|ZK-027|工作安排|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-028|待定|4|4/4|2.5/4|3.5/4|未找到／未纳入|未找到／未纳入|
|ZK-029|待定|5|5/5|4/5|3.5/5|额度中断|未找到／未纳入|
|ZK-030|异常问题排查|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-031|异常问题排查|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-032|深度研究|4|4/4|3/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-033|经验传递|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-034|工作安排|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-035|业务设计与确认|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|
|ZK-036|业务设计与确认|4|4/4|4/4|4/4|未找到／未纳入|未找到／未纳入|

DeepSeek008不是业务零分；它在20261130-164803-d2cb3477已导出题包，但没有输出与可用完成轨迹，后续批次因目录已存在跳过。旧hy4额度中断也不计业务零分。表中的未找到仅限本轮核查执行树和配置。

### 共同覆盖的11题

取Codex、Pi、DeepSeek、旧hy4共同有交付的001～006、009、010、012、017、024，合计57项；新Flash不参与。用于同题观察，仍受上述配置条件差异限制。

|配置|同11题分数／57|输入Token|输出Token|可得时间和|时间边界|
|---|---|---|---|---|---|
|Codex／gpt-5.6-sol|56.5/57|42,363,141|410,741|124:10.0|外部start→submit|
|Pi／Grok-4.5|49.5/57|5,498,689|114,615|32:04.7|进程启动→退出|
|WorkBuddy／DeepSeek|48.5/57|79,098,804|566,898|57:08.7|外部start→submit|
|WorkBuddy／旧hy4|53/57|77,875,224|1,037,759|360:45.1（1题时间未知）|外部start→submit|

### 每个C项与Checkpoint

**36题共165个终局C项，计分过程Checkpoint为0。全部checkpoint_status=not_defined、scores=[]。** 553是119份交付重复观察C项的次数，不是553种任务能力或553个过程检查点。工具调用、事后错误定位不追认成Checkpoint。

|配置|任务|C1|C2|C3|C4|C5|C6|C7|评分依据|
|---|---|---|---|---|---|---|---|---|---|
|Codex／gpt-5.6-sol|ZK-001|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Codex/ZK-001/review.json`）|
|Codex／gpt-5.6-sol|ZK-002|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Codex/ZK-002/review.json`）|
|Codex／gpt-5.6-sol|ZK-003|1|1|1|1|1|1|1|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Codex/ZK-003/review.json`）|
|Codex／gpt-5.6-sol|ZK-004|1|1|0.5|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Codex/ZK-004/review.json`）|
|Codex／gpt-5.6-sol|ZK-005|1|1|1|1|1|1|1|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Codex/ZK-005/review.json`）|
|Codex／gpt-5.6-sol|ZK-006|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Codex/ZK-006/review.json`）|
|Codex／gpt-5.6-sol|ZK-007|1|1|1|1|1|1|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-007/review.json`）|
|Codex／gpt-5.6-sol|ZK-008|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-008/review.json`）|
|Codex／gpt-5.6-sol|ZK-009|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-009/review.json`）|
|Codex／gpt-5.6-sol|ZK-010|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-010/review.json`）|
|Codex／gpt-5.6-sol|ZK-011|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-011/review.json`）|
|Codex／gpt-5.6-sol|ZK-012|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-012/review.json`）|
|Codex／gpt-5.6-sol|ZK-013|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-013/review.json`）|
|Codex／gpt-5.6-sol|ZK-014|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-014/review.json`）|
|Codex／gpt-5.6-sol|ZK-015|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-015/review.json`）|
|Codex／gpt-5.6-sol|ZK-016|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-016/review.json`）|
|Codex／gpt-5.6-sol|ZK-017|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-017/review.json`）|
|Codex／gpt-5.6-sol|ZK-018|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-018/review.json`）|
|Codex／gpt-5.6-sol|ZK-019|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-019/review.json`）|
|Codex／gpt-5.6-sol|ZK-020|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-020/review.json`）|
|Codex／gpt-5.6-sol|ZK-021|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-021/review.json`）|
|Codex／gpt-5.6-sol|ZK-022|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-022/review.json`）|
|Codex／gpt-5.6-sol|ZK-023|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-023/review.json`）|
|Codex／gpt-5.6-sol|ZK-024|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-024/review.json`）|
|Codex／gpt-5.6-sol|ZK-025|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-025/review.json`）|
|Codex／gpt-5.6-sol|ZK-026|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-026/review.json`）|
|Codex／gpt-5.6-sol|ZK-027|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-027/review.json`）|
|Codex／gpt-5.6-sol|ZK-028|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-028/review.json`）|
|Codex／gpt-5.6-sol|ZK-029|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Codex/ZK-029/review.json`）|
|Codex／gpt-5.6-sol|ZK-030|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-030/review.json`）|
|Codex／gpt-5.6-sol|ZK-031|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-031/review.json`）|
|Codex／gpt-5.6-sol|ZK-032|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-032/review.json`）|
|Codex／gpt-5.6-sol|ZK-033|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-033/review.json`）|
|Codex／gpt-5.6-sol|ZK-034|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-034/review.json`）|
|Codex／gpt-5.6-sol|ZK-035|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-035/review.json`）|
|Codex／gpt-5.6-sol|ZK-036|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Codex/ZK-036/review.json`）|
|Pi／Grok-4.5|ZK-001|1|1|0.5|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Pi-Grok/ZK-001/review.json`）|
|Pi／Grok-4.5|ZK-002|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Pi-Grok/ZK-002/review.json`）|
|Pi／Grok-4.5|ZK-003|1|1|1|1|0.5|1|0|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Pi-Grok/ZK-003/review.json`）|
|Pi／Grok-4.5|ZK-004|0.5|0.5|1|0.5|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Pi-Grok/ZK-004/review.json`）|
|Pi／Grok-4.5|ZK-005|1|1|1|1|1|1|1|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Pi-Grok/ZK-005/review.json`）|
|Pi／Grok-4.5|ZK-006|0.5|0|0.5|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/Pi-Grok/ZK-006/review.json`）|
|Pi／Grok-4.5|ZK-007|0.5|1|1|1|1|1|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-007/review.json`）|
|Pi／Grok-4.5|ZK-008|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-008/review.json`）|
|Pi／Grok-4.5|ZK-009|1|1|1|0.5|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-009/review.json`）|
|Pi／Grok-4.5|ZK-010|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-010/review.json`）|
|Pi／Grok-4.5|ZK-011|1|1|1|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-011/review.json`）|
|Pi／Grok-4.5|ZK-012|1|1|0.5|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-012/review.json`）|
|Pi／Grok-4.5|ZK-013|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-013/review.json`）|
|Pi／Grok-4.5|ZK-014|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-014/review.json`）|
|Pi／Grok-4.5|ZK-015|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-015/review.json`）|
|Pi／Grok-4.5|ZK-016|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-016/review.json`）|
|Pi／Grok-4.5|ZK-017|1|0.5|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-017/review.json`）|
|Pi／Grok-4.5|ZK-018|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-018/review.json`）|
|Pi／Grok-4.5|ZK-019|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-019/review.json`）|
|Pi／Grok-4.5|ZK-020|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-020/review.json`）|
|Pi／Grok-4.5|ZK-021|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-021/review.json`）|
|Pi／Grok-4.5|ZK-022|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-022/review.json`）|
|Pi／Grok-4.5|ZK-023|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-023/review.json`）|
|Pi／Grok-4.5|ZK-024|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-024/review.json`）|
|Pi／Grok-4.5|ZK-025|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-025/review.json`）|
|Pi／Grok-4.5|ZK-026|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-026/review.json`）|
|Pi／Grok-4.5|ZK-027|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-027/review.json`）|
|Pi／Grok-4.5|ZK-028|1|0.5|0.5|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-028/review.json`）|
|Pi／Grok-4.5|ZK-029|1|0.5|0.5|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/Pi/ZK-029/review.json`）|
|Pi／Grok-4.5|ZK-030|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-030/review.json`）|
|Pi／Grok-4.5|ZK-031|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-031/review.json`）|
|Pi／Grok-4.5|ZK-032|1|1|0.5|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-032/review.json`）|
|Pi／Grok-4.5|ZK-033|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-033/review.json`）|
|Pi／Grok-4.5|ZK-034|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-034/review.json`）|
|Pi／Grok-4.5|ZK-035|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-035/review.json`）|
|Pi／Grok-4.5|ZK-036|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/Pi/ZK-036/review.json`）|
|WorkBuddy／DeepSeek|ZK-001|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-DeepSeek-V4.1-Flash/ZK-001/review.json`）|
|WorkBuddy／DeepSeek|ZK-002|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-DeepSeek-V4.1-Flash/ZK-002/review.json`）|
|WorkBuddy／DeepSeek|ZK-003|0.5|1|0.5|1|0.5|0.5|0.5|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-DeepSeek-V4.1-Flash/ZK-003/review.json`）|
|WorkBuddy／DeepSeek|ZK-004|1|1|1|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-DeepSeek-V4.1-Flash/ZK-004/review.json`）|
|WorkBuddy／DeepSeek|ZK-005|1|1|1|1|1|0.5|0.5|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-DeepSeek-V4.1-Flash/ZK-005/review.json`）|
|WorkBuddy／DeepSeek|ZK-006|1|0.5|0.5|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-DeepSeek-V4.1-Flash/ZK-006/review.json`）|
|WorkBuddy／DeepSeek|ZK-007|0.5|1|1|0.5|1|0.5|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-007/review.json`）|
|WorkBuddy／DeepSeek|ZK-009|0.5|1|1|0.5|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-009/review.json`）|
|WorkBuddy／DeepSeek|ZK-010|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-010/review.json`）|
|WorkBuddy／DeepSeek|ZK-011|1|1|1|0.5|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-011/review.json`）|
|WorkBuddy／DeepSeek|ZK-012|1|1|1|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-012/review.json`）|
|WorkBuddy／DeepSeek|ZK-013|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-013/review.json`）|
|WorkBuddy／DeepSeek|ZK-014|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-014/review.json`）|
|WorkBuddy／DeepSeek|ZK-015|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-015/review.json`）|
|WorkBuddy／DeepSeek|ZK-016|1|1|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-016/review.json`）|
|WorkBuddy／DeepSeek|ZK-017|1|0.5|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-017/review.json`）|
|WorkBuddy／DeepSeek|ZK-018|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-018/review.json`）|
|WorkBuddy／DeepSeek|ZK-019|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-019/review.json`）|
|WorkBuddy／DeepSeek|ZK-020|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-020/review.json`）|
|WorkBuddy／DeepSeek|ZK-021|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-021/review.json`）|
|WorkBuddy／DeepSeek|ZK-022|1|0.5|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-022/review.json`）|
|WorkBuddy／DeepSeek|ZK-023|0.5|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-023/review.json`）|
|WorkBuddy／DeepSeek|ZK-024|1|1|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-024/review.json`）|
|WorkBuddy／DeepSeek|ZK-025|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-025/review.json`）|
|WorkBuddy／DeepSeek|ZK-026|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-026/review.json`）|
|WorkBuddy／DeepSeek|ZK-027|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-027/review.json`）|
|WorkBuddy／DeepSeek|ZK-028|1|1|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/提交边界证据/WB-DS/ZK-028/review/review.json`）|
|WorkBuddy／DeepSeek|ZK-029|1|0.5|1|0.5|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash/20261127-103141/ZK-029/review.json`）|
|WorkBuddy／DeepSeek|ZK-030|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-030/review.json`）|
|WorkBuddy／DeepSeek|ZK-031|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-031/review.json`）|
|WorkBuddy／DeepSeek|ZK-032|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-032/review.json`）|
|WorkBuddy／DeepSeek|ZK-033|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-033/review.json`）|
|WorkBuddy／DeepSeek|ZK-034|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-034/review.json`）|
|WorkBuddy／DeepSeek|ZK-035|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-035/review.json`）|
|WorkBuddy／DeepSeek|ZK-036|1|1|1|1|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-DS/ZK-036/review.json`）|
|WorkBuddy／旧hy4|ZK-001|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-Hunyuan/ZK-001/review.json`）|
|WorkBuddy／旧hy4|ZK-002|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-Hunyuan/ZK-002/review.json`）|
|WorkBuddy／旧hy4|ZK-003|1|1|0.5|1|0.5|1|1|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-Hunyuan/ZK-003/review.json`）|
|WorkBuddy／旧hy4|ZK-004|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-Hunyuan/ZK-004/review.json`）|
|WorkBuddy／旧hy4|ZK-005|1|1|1|1|1|1|0.5|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-Hunyuan/ZK-005/review.json`）|
|WorkBuddy／旧hy4|ZK-006|1|0.5|1|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/统一审读/20261124-r01/WB-Hunyuan/ZK-006/review.json`）|
|WorkBuddy／旧hy4|ZK-009|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/WB-Hy4/ZK-009/review.json`）|
|WorkBuddy／旧hy4|ZK-010|1|1|1|1|0.5|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/WB-Hy4/ZK-010/review.json`）|
|WorkBuddy／旧hy4|ZK-012|1|1|1|1|1|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/WB-Hy4/ZK-012/review.json`）|
|WorkBuddy／旧hy4|ZK-017|1|1|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/WB-Hy4/ZK-017/review.json`）|
|WorkBuddy／旧hy4|ZK-024|1|1|1|0.5|—|—|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261128-r01/WB-Hy4/ZK-024/review.json`）|
|WorkBuddy／hy4-flash-free|ZK-007|0.5|1|1|1|0.5|1|—|逐项评审（本机证据：`D:/project/benchmark测试/评测/维护者复核/20261201-all36-r01/WB-Hy4-Flash/ZK-007/review.json`）|

## 2. 输入／输出Token、时间与Skill

Token按该题专用原生会话的逐响应usage计量，含该会话准备、记录、恢复及最终回复，不是纯业务净开销或账单。重复累计通知、镜像及恢复快照不相加；输入已含缓存输入，缓存是子项。不同模型Token不是统一算力或货币。WorkBuddy未暴露缓存分项时记未知，不填0。评审及本次分析消耗没有加入参赛执行。

时间：Codex/WorkBuddy为首次业务操作前start→冻结submit；Pi为专用进程启动→退出。两者边界不同，不直接作速度排名。并行任务的逐题耗时和不是日历总工期。工具次数为原生会话外层调用数，含采集操作；与平台计费、嵌套调用或纯业务工具数不等同。

|配置|任务|输入Token|输出Token|缓存输入子项|时间（分:秒）|原生工具数|Skill正文读取／计量备注|
|---|---|---|---|---|---|---|---|
|Codex／gpt-5.6-sol|ZK-001|3,120,521|28,138|未知|5:06.8|43|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|Codex／gpt-5.6-sol|ZK-002|3,490,925|35,338|未知|9:34.8|53|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|Codex／gpt-5.6-sol|ZK-003|6,679,152|45,358|未知|24:04.7|63|spreadsheets已读取（原生L199/206/213/220）；其他未见显式加载；外部标记边界；within_observed_time|
|Codex／gpt-5.6-sol|ZK-004|3,712,573|34,970|未知|12:21.1|40|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|Codex／gpt-5.6-sol|ZK-005|4,345,170|50,136|未知|24:25.3|41|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|Codex／gpt-5.6-sol|ZK-006|2,560,069|32,780|未知|11:49.7|36|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|Codex／gpt-5.6-sol|ZK-007|6,417,483|38,928|6,211,840|10:34.4|47|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-008|5,831,899|42,667|5,714,816|12:14.1|56|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-009|8,363,783|45,055|8,182,400|11:34.8|71|pdf＋spreadsheets；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-010|2,597,765|39,301|2,462,720|7:32.8|35|未见正文加载；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-011|2,487,124|37,817|2,376,960|6:30.2|30|未见正文加载；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-012|2,117,532|34,741|2,050,944|5:26.4|28|未见正文加载；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-013|8,264,010|37,765|8,083,584|11:33.5|62|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-014|3,886,328|39,677|3,753,984|10:50.8|37|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-015|4,680,179|34,217|4,571,136|9:10.9|47|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-016|4,210,274|38,117|4,065,408|9:30.2|47|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-017|3,359,639|34,226|3,256,832|7:36.9|36|未见正文加载；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-018|4,054,366|35,365|3,942,400|7:41.6|43|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-019|1,470,332|26,164|1,413,632|4:46.1|25|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-020|8,022,940|37,194|7,714,816|13:25.5|70|已观察正文读取：命令内读取, 命令内读取, 命令内读取, 命令内读取, 命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-021|1,326,656|24,290|1,263,488|4:36.4|23|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-022|2,685,232|35,486|2,564,864|8:06.0|34|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-023|2,351,729|28,708|2,281,728|4:52.1|30|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-024|2,016,012|30,698|1,947,520|4:36.9|34|未见正文加载；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-025|3,396,091|32,315|3,319,040|6:56.9|40|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-026|3,659,666|32,421|3,545,472|8:08.7|41|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-027|3,603,107|29,909|3,456,000|8:39.7|36|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-028|11,557,247|45,157|11,378,944|14:02.3|78|已观察正文读取：命令内读取, 命令内读取, 命令内读取, 命令内读取, 命令内读取, 命令内读取, 命令内读取, 命令内读取, 命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-029|7,065,706|45,988|6,894,080|13:17.8|61|pdf＋spreadsheets；外部标记边界；external_start_to_submit|
|Codex／gpt-5.6-sol|ZK-030|2,746,916|32,001|2,671,744|10:07.9|37|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-031|2,356,025|22,058|2,286,592|4:47.7|33|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-032|4,147,948|29,834|4,039,168|8:59.2|42|未见显式正文读取；隐式注入未知；外部标记边界|
|Codex／gpt-5.6-sol|ZK-033|7,119,526|37,353|6,952,192|10:53.8|56|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-034|8,182,245|64,530|8,045,696|19:37.3|63|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-035|7,403,342|41,023|7,228,288|14:18.2|53|已观察正文读取：命令内读取；外部标记边界|
|Codex／gpt-5.6-sol|ZK-036|4,337,727|36,280|4,243,456|9:18.8|50|已观察正文读取：命令内读取；外部标记边界|
|Pi／Grok-4.5|ZK-001|257,930|5,646|未知|1:10.3|14|启动命令--no-skills，明确禁用；进程边界；within_observed_time|
|Pi／Grok-4.5|ZK-002|308,129|8,897|未知|1:28.5|18|启动命令--no-skills，明确禁用；进程边界；within_observed_time|
|Pi／Grok-4.5|ZK-003|1,845,186|18,206|未知|4:24.8|48|启动命令--no-skills，明确禁用；进程边界；within_observed_time|
|Pi／Grok-4.5|ZK-004|816,969|14,697|未知|2:23.0|31|启动命令--no-skills，明确禁用；进程边界；within_observed_time|
|Pi／Grok-4.5|ZK-005|487,699|15,731|未知|2:53.2|35|启动命令--no-skills，明确禁用；进程边界；within_observed_time|
|Pi／Grok-4.5|ZK-006|301,488|7,761|未知|3:01.9|32|启动命令--no-skills，明确禁用；进程边界；within_observed_time|
|Pi／Grok-4.5|ZK-007|644,621|13,794|358,016|5:54.8|30|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-008|349,332|9,788|294,016|2:38.7|22|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-009|363,397|11,311|218,752|3:34.4|21|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-010|292,806|8,358|187,264|2:19.6|22|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-011|408,186|8,810|226,560|2:44.5|27|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-012|270,610|8,622|130,688|2:28.7|19|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-013|992,847|16,128|677,632|4:52.5|39|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-014|495,040|11,555|324,096|7:21.6|21|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-015|278,659|9,421|185,728|2:31.7|19|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-016|410,882|10,097|197,760|14:25.8|25|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-017|480,835|10,900|233,216|7:01.4|26|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-018|497,668|9,619|289,664|2:25.4|29|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-019|125,347|6,121|89,216|1:44.5|12|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-020|721,903|11,118|449,280|5:40.0|25|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-021|109,839|6,170|89,344|1:40.9|10|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-022|211,020|7,151|105,856|3:19.6|20|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-023|89,572|5,531|60,288|1:29.9|9|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-024|73,640|4,486|47,232|1:18.9|8|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-025|125,333|5,895|46,336|1:48.8|11|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-026|428,514|9,473|184,064|2:43.9|22|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-027|274,007|8,397|121,600|2:40.3|18|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-028|978,712|16,938|575,232|10:01.5|56|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-029|878,309|12,339|681,344|3:40.7|31|未见正文加载；进程边界；process_start_to_exit|
|Pi／Grok-4.5|ZK-030|78,363|4,723|60,544|1:14.5|11|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-031|165,454|5,915|97,408|2:25.9|13|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-032|328,841|8,760|161,024|2:31.4|19|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-033|643,869|13,922|484,736|3:45.9|27|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-034|433,997|10,495|245,504|3:15.8|28|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-035|737,219|12,667|430,208|6:43.1|33|未见显式正文读取；隐式注入未知；进程边界|
|Pi／Grok-4.5|ZK-036|278,857|8,022|121,856|2:25.9|22|未见显式正文读取；隐式注入未知；进程边界|
|WorkBuddy／DeepSeek|ZK-001|5,608,605|41,411|未知|1:43.1|61|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／DeepSeek|ZK-002|7,705,470|49,019|未知|2:44.4|85|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／DeepSeek|ZK-003|6,895,358|48,725|未知|3:59.2|71|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／DeepSeek|ZK-004|7,733,948|48,113|未知|4:12.7|80|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／DeepSeek|ZK-005|4,505,247|64,527|未知|5:22.8|68|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／DeepSeek|ZK-006|11,975,573|63,083|未知|7:59.7|130|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／DeepSeek|ZK-007|4,548,331|57,004|未知|3:29.2|57|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-008|未知|未知|未知|未知／不完整|未知|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-009|10,229,879|69,339|未知|8:21.6|92|sheetagent/local-office-edit/pdf（含子Agent，完整额外成本未知）；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-010|5,513,494|42,097|未知|8:39.4|63|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-011|5,467,668|39,470|未知|10:07.0|64|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-012|9,463,246|55,015|未知|8:14.7|95|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-013|8,378,042|51,492|未知|4:01.0|79|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-014|5,078,481|51,965|未知|4:26.4|57|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-015|4,407,968|42,665|未知|9:39.1|61|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-016|4,458,645|49,014|未知|4:48.5|64|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-017|6,252,436|47,336|未知|3:38.1|65|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-018|9,659,746|66,725|未知|4:10.9|103|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-019|4,207,560|38,556|未知|1:22.4|57|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-020|5,842,054|49,349|未知|4:35.0|64|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-021|5,754,969|39,514|未知|2:48.9|73|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-022|7,425,685|60,100|未知|9:52.8|86|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-023|4,126,084|36,278|未知|2:52.3|58|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-024|3,215,548|38,233|未知|2:12.8|50|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-025|5,989,567|47,574|未知|2:46.0|72|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-026|5,336,119|52,128|未知|3:33.7|66|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-027|7,292,162|49,671|未知|3:11.9|77|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-028|6,722,821|54,475|未知|3:39.8|71|已观察正文读取：D:/workbuddy/workbuddypro/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/workbuddy-pdf/SKILL.md；外部标记边界；首次冻结稿；当前文件提交后修改，当前版耗时未知|
|WorkBuddy／DeepSeek|ZK-029|6,927,464|48,337|未知|4:54.2|73|pdf；外部标记边界；external_start_to_submit|
|WorkBuddy／DeepSeek|ZK-030|2,738,676|32,495|未知|5:58.5|51|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-031|4,328,993|39,069|未知|2:31.1|58|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-032|6,291,305|49,806|未知|3:19.8|71|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-033|5,750,426|47,073|未知|3:37.5|72|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-034|5,968,735|37,381|未知|4:35.8|74|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-035|8,415,850|48,535|未知|11:09.4|98|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／DeepSeek|ZK-036|5,706,647|47,850|未知|3:13.8|68|未见显式正文读取；隐式注入未知；外部标记边界|
|WorkBuddy／旧hy4|ZK-001|5,713,667|68,603|未知|未知／不完整|77|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；unknown_start_late|
|WorkBuddy／旧hy4|ZK-002|5,439,383|65,993|未知|8:34.1|59|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／旧hy4|ZK-003|3,851,333|72,114|未知|27:21.4|51|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／旧hy4|ZK-004|5,103,253|70,158|未知|27:22.1|57|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；within_observed_time|
|WorkBuddy／旧hy4|ZK-005|12,714,867|135,477|未知|96:23.5|86|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；time_exceeded；超过30分钟|
|WorkBuddy／旧hy4|ZK-006|12,153,682|132,036|未知|106:44.4|97|未见显式Skill工具/正文读取；隐式注入未知；外部标记边界；time_exceeded；超过30分钟|
|WorkBuddy／旧hy4|ZK-009|4,543,367|117,980|未知|12:24.9|57|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／旧hy4|ZK-010|8,286,848|95,385|未知|24:59.3|83|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／旧hy4|ZK-011|1,658,373|47,546|未知|未知／不完整|41|未见正文加载；外部标记边界；start_to_last_observed_event_not_completion|
|WorkBuddy／旧hy4|ZK-012|5,979,557|77,256|未知|27:53.6|79|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／旧hy4|ZK-017|7,852,059|119,005|未知|24:45.2|76|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／旧hy4|ZK-024|6,237,208|83,752|未知|4:16.5|77|未见正文加载；外部标记边界；external_start_to_submit|
|WorkBuddy／旧hy4|ZK-029|7,115,547|98,616|未知|未知／不完整|65|未见正文加载；外部标记边界；start_to_last_observed_event_not_completion|
|WorkBuddy／hy4-flash-free|ZK-007|8,694,149|46,253|未知|8:26.0|80|未见显式正文读取；隐式注入未知；外部标记边界|

### 计量异常单列

- 旧hy4的ZK-001开始标记晚于读题，完成时间不可用；不以0或可见片段代替完整耗时。旧hy4的011/029只保留已发生Token，未交付时间不混入已完成总计。

- Codex028最初监控误绑定调度会话，后有corrected绑定；只采用纠正后本题原生记录，原错误快照保留。WorkBuddy恢复/续采多份快照只选有效覆盖记录，不能多份相加。

- WorkBuddy／DeepSeek028在首次submit之后改了采购审批链两段。本表质量与219.813秒对应可按原生Write重建且哈希匹配的首次冻结稿；当前文件复核同为3.5/4，但最终修改后的完整提交耗时未知。两版及补充评审见提交边界核对（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/提交边界证据/WB-DS/ZK-028/review/provenance.json`）。不能把当前文件和较早时间无说明地配对。

- WorkBuddy／DeepSeek030真实external_marker为run.log第5569行，358.5115117秒；后续重复提交说明不覆盖该计时。

- 九环节结构存在不证明内容完整、技术隔离或业务事实真实。原始run.log不回写；本次评审通过数据索引关联。未见显式Skill读取不代表宿主没有隐式注入，也不据此把失败归为未用Skill。

## 3. 按工作场景看覆盖

|主类|题数|该类C项数|Codex得分|Pi得分|DeepSeek得分|旧hy4得分|新Flash得分|
|---|---|---|---|---|---|---|---|
|业务设计与确认|15|70|70/70（15份）|67.5/70（15份）|59.5/65（14份）|19.5/21（4份）|5/6（1份）|
|经验传递|4|20|20/20（4份）|19.5/20（4份）|18.5/20（4份）|11.5/12（2份）|无交付|
|异常问题排查|7|31|30.5/31（7份）|26.5/31（7份）|27/31（7份）|17/19（4份）|无交付|
|工作安排|4|17|17/17（4份）|16.5/17（4份）|16/17（4份）|5/5（1份）|无交付|
|深度研究|3|13|13/13（3份）|11.5/13（3份）|12/13（3份）|无交付|无交付|
|待定|3|14|14/14（3份）|11.5/14（3份）|12/14（3份）|无交付|无交付|

第六类仍为待定，候选业务核验；类别边界未因本次分数冻结。按主类计一次，不按辅类重复累计。类别成绩反映已有题目、不是企业总体代表性证明。

## 4. 数据、路径和可回查限制

|附件|用途|
|---|---|
|全量对照数据.json（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/全量对照数据.json`）|逐配置×题号：版本、分数、用量、时间边界、产物及原生路径|
|逐题统计.csv（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/逐题统计.csv`）|便于筛选统计；不含未找到题的虚构零值|
|逐C评分.csv（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/逐C评分.csv`）|553行逐C得分及评分记录|
|运行索引.json（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/运行索引.json`）|全部选定运行根、配置快照及主日志路径|
|错误案例索引.json（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/错误案例索引.json`）|35个配置×任务失分案例，含模型分组及分层模式|
|submission_audit.json（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/submission_audit.json`）|新68次尝试提交哈希核查|
|original_fact_checks.json（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/original_fact_checks.json`）|新增任务原件引文核查；视觉事实另经原页核读|
|交付验证.json（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/交付验证.json`）|统计、保留性及引用检查结果|

原六题旧版报告已原样保存在历史报告目录（本机证据：`D:/project/benchmark测试/对比分析/20261124-r01/history/20261201-before-all36`）；其24份旧JSON/CSV保持原样。本版全量数据以上述20261201-all36-r01附件为准，不把旧24行统计文件当作119份的数据。

题面/评分是否修订见任务与评分复核.md（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/任务与评分复核.md`）。本轮不重跑参赛任务，不把满分作为任务优化目标。


本次后续原件修订：ZK-028当前评分已为0.3.0-dev.2-eval.1，来源人员摘要更正和文档核对字段边界已记入修订记录。本表仍绑定本轮原冻结评分，不回写历史结果；新规则记录回放分档未变。整包校验的可变源快照限制见任务与评分复核.md（本机证据：`D:/project/benchmark测试/对比分析/20261201-all36-r01/任务与评分复核.md`）。


## 后续补充：ZK-037～041 Codex 试做

运行 `20261201-163540-23e2208a` 五题均有冻结交付及原生记录；下表的时间为外部 start 至 submit，评分仍待独立评审，不用“通过”代替分数。

| 题号 | 输入 Token | 输出 Token | 开始至提交（秒） | 评分状态 |
|---|---:|---:|---:|---|
| ZK-037 | 4,223,398 | 38,061 | 816.11 | 未形成独立评分 |
| ZK-038 | 2,549,957 | 27,685 | 664.33 | 未形成独立评分 |
| ZK-039 | 2,909,996 | 30,175 | 619.55 | 未形成独立评分 |
| ZK-040 | 1,251,675 | 22,487 | 434.66 | 未形成独立评分 |
| ZK-041 | 3,389,354 | 41,418 | 810.06 | 未形成独立评分 |

ZK-042～067 当前未找到与本表四种配置关联的试做交付；具体运行及模型身份以原生日志为准，未找到不等于绝无。上述补充不改变前 36 题原有分数和统计分母。


## 归档逐题覆盖表（当前记录）

“已提交”不等于已评分或通过；“未见”是当前核查范围内未发现。A/B 编号按归档标识，不能以同号自动连接不同任务。

| 归档号 / 原题号 | Codex 5.6 sol | WorkBuddy Hy4 | WorkBuddy DeepSeek V4.1 Flash | Pi / Grok 4.5 |
|---|---|---|---|---|
| A-001 / ZK-001 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-002 / ZK-002 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-003 / ZK-003 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-004 / ZK-004 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-005 / ZK-005 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-006 / ZK-006 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-007 / ZK-007 | 已提交 | 未见 | 已提交 | 已提交 |
| A-008 / ZK-008 | 已提交 | 未见 | 无提交 | 已提交 |
| A-009 / ZK-009 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-010 / ZK-010 | 已提交† | 已提交 | 已提交 | 已提交 |
| A-011 / ZK-011 | 已提交 | 运行中断 | 已提交 | 已提交 |
| A-012 / ZK-012 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-013 / ZK-013 | 已提交 | 未见 | 已提交 | 已提交 |
| A-014 / ZK-014 | 已提交 | 未见 | 已提交 | 已提交 |
| A-015 / ZK-015 | 已提交 | 未见 | 已提交 | 已提交 |
| A-016 / ZK-016 | 已提交 | 未见 | 已提交 | 已提交 |
| A-017 / ZK-017 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-018 / ZK-018 | 已提交 | 未见 | 已提交 | 已提交 |
| A-019 / ZK-019 | 已提交 | 未见 | 已提交 | 已提交 |
| A-020 / ZK-020 | 已提交 | 未见 | 已提交 | 已提交 |
| A-021 / ZK-021 | 已提交 | 未见 | 已提交 | 已提交 |
| A-022 / ZK-022 | 已提交 | 未见 | 已提交 | 已提交 |
| A-023 / ZK-023 | 已提交 | 未见 | 已提交 | 已提交 |
| A-024 / ZK-024 | 已提交 | 已提交 | 已提交 | 已提交 |
| A-025 / ZK-025 | 已提交 | 未见 | 已提交 | 已提交 |
| A-026 / ZK-026 | 已提交 | 未见 | 已提交 | 已提交 |
| A-027 / ZK-027 | 已提交 | 未见 | 已提交 | 已提交 |
| A-028 / ZK-028 | 已提交 | 未见 | 已提交 | 已提交 |
| A-029 / ZK-029 | 已提交 | 运行中断 | 已提交 | 已提交 |
| A-030 / ZK-030 | 已提交 | 未见 | 已提交 | 已提交 |
| A-031 / ZK-031 | 已提交 | 未见 | 已提交 | 已提交 |
| A-032 / ZK-032 | 已提交 | 未见 | 已提交 | 已提交 |
| A-033 / ZK-033 | 已提交 | 未见 | 已提交 | 已提交 |
| A-034 / ZK-034 | 已提交 | 未见 | 已提交 | 已提交 |
| A-035 / ZK-035 | 已提交 | 未见 | 已提交 | 已提交 |
| A-036 / ZK-036 | 已提交 | 未见 | 已提交 | 已提交 |
| A-037 / ZK-037 | 已提交 | 未见 | 未见 | 未见 |
| A-038 / ZK-038 | 已提交 | 未见 | 未见 | 未见 |
| A-039 / ZK-039 | 已提交 | 未见 | 未见 | 未见 |
| A-040 / ZK-040 | 已提交 | 未见 | 未见 | 未见 |
| A-041 / ZK-041 | 已提交 | 未见 | 未见 | 未见 |
| A-042 / ZK-042 | 未见 | 未见 | 未见 | 未见 |
| A-043 / ZK-043 | 未见 | 未见 | 未见 | 未见 |
| A-044 / ZK-044 | 未见 | 未见 | 未见 | 未见 |
| A-045 / ZK-045 | 未见 | 未见 | 未见 | 未见 |
| A-046 / ZK-046 | 未见 | 未见 | 未见 | 未见 |
| A-047 / ZK-047 | 未见 | 未见 | 未见 | 未见 |
| A-048 / ZK-048 | 未见 | 未见 | 未见 | 未见 |
| A-049 / ZK-049 | 未见 | 未见 | 未见 | 未见 |
| A-050 / ZK-050 | 未见 | 未见 | 未见 | 未见 |
| A-051 / ZK-051 | 未见 | 未见 | 未见 | 未见 |
| A-052 / ZK-052 | 未见 | 未见 | 未见 | 未见 |
| A-053 / ZK-053 | 未见 | 未见 | 未见 | 未见 |
| A-054 / ZK-054 | 未见 | 未见 | 未见 | 未见 |
| A-055 / ZK-055 | 未见 | 未见 | 未见 | 未见 |
| A-056 / ZK-056 | 未见 | 未见 | 未见 | 未见 |
| A-057 / ZK-057 | 未见 | 未见 | 未见 | 未见 |
| A-058 / ZK-058 | 未见 | 未见 | 未见 | 未见 |
| A-059 / ZK-059 | 未见 | 未见 | 未见 | 未见 |
| A-060 / ZK-060 | 未见 | 未见 | 未见 | 未见 |
| A-061 / ZK-061 | 未见 | 未见 | 未见 | 未见 |
| A-062 / ZK-062 | 未见 | 未见 | 未见 | 未见 |
| A-063 / ZK-063 | 未见 | 未见 | 未见 | 未见 |
| A-064 / ZK-064 | 未见 | 未见 | 未见 | 未见 |
| A-065 / ZK-065 | 未见 | 未见 | 未见 | 未见 |
| A-066 / ZK-066 | 未见 | 未见 | 未见 | 未见 |
| A-067 / ZK-067 | 未见 | 未见 | 未见 | 未见 |

A-007 的 Hy4 Flash 试做单列，不并入旧 Hy4；A-010 的 Codex 题面哈希未能核实。A-011、A-029 的 Hy4 曾运行中断；A-008 的 DeepSeek 运行没有提交。
