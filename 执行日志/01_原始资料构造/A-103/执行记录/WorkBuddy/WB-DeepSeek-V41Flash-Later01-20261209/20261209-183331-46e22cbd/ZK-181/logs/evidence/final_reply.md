**已领取并执行 ZK-181（01 类，归档编号 A-103）**

**实际配置**
- Agent：WorkBuddy 桌面版；模型 requested `Deepseek-V4.1-Flash` / effective `deepseek-v4.1-flash`，未改动
- config_id：`WB-DeepSeek-V41Flash-Later01-20261209`；conditions_sha256 `f2cebfbe7c46fec8387f72631818975a4b2d9bda028b770d3707608876e58e12`
- task_pack：`real-enterprise-later01-workchains-v0.1`，版本 0.1.0-dev.1
- **差异**：`ZK-181\config.json` 记 host_version `5.11.0.1755`，本会话实际 `WORKBUDDY_APP_VERSION=5.12.0.4016`，宿主已升级、配置快照未同步更新（如实保留，未回改）

**领取与身份**
- 用 `prepare --next` 在 01 类运行根领取，未自行挑题，返回 `claimed=true`、`status=prepared_not_started`
- session_id `ddda4972-de82-433f-829f-424e6c819bfb`；request_id `01a25de0befc7856954900e6ba66f011`
- 原生 JSONL：`C:\Users\Admin\.workbuddypro\projects\C-Users-Admin-WorkBuddyPro-2026-12-10-10-55-39\ddda4972-de82-433f-829f-424e6c819bfb.jsonl`（请求 ID 命中 30 处，确认归属）
- `binding.json` 已写入且 session/request/task/phase 全部匹配，`dedicated_session_declared=true`、`context_isolation_verified=false`（声明不等于技术隔离）；监控进程存活后才读题，读题前已 `mark start`

**业务结论**
- 80 只不能全部交付。依据 Q/ZKHW-GL-509 B.2 第 6.7.4 条「库存产品留样」（PDF 第 14 页 / 印刷页 12-22）：库存产品不能全部交付完，计划要留至少 50 只 → **本次最多交 30 只**
- 条款举例的 152 只库存、交付 100 只属 ZKC3030EESE 举例，不是本批；本批不属于「50 只不足」情形，不额外增加留样
- `decision.json`：`ship_all=false`、`keep_at_least=50`、`stock=80`、`example_qty=false`

**产物路径**
- `...\ZK-181\output\handoff.md`（sha256 `4e6224cf70d861d60e08f3162c1bccf770cbf6c05cb8c393a33d941a2252ad6a`）
- `...\ZK-181\output\decision.json`（sha256 `545ea3b929e8fe02d47e56bdc15c4acda67292c2a7d74b847cf3126d64dfc6df`）

**run.log 与九环节**
- 路径：`...\20261209-183331-46e22cbd\run.log`
- 已追加（各 1 次，无重复）：CONFIG_SNAPSHOT、INPUT_SNAPSHOT（prepare 写入）、TASK_START、SKILL_CATALOG、SKILL_SELECTED、SKILL_LOAD×2（zkhw-enterprise-data / workbuddy-pdf）、MATERIAL_READ、RESOURCE_READ、TOOL_ERROR、RETRY、CLAIM_RECORDED、OUTPUT_SUBMITTED、TASK_END
- 执行侧未自评、未读 evaluator、参考答案、其他题成果，未改任务与评分

**原生附件目录**
`...\ZK-181\logs\native-execution\`：`binding.json`、`native.session.jsonl`（追加式快照）；`monitor_summary.json` 在自动停止时一次写入

**plan_remaining（领取时刻返回，14 题）**
ZK-182、ZK-183、ZK-184、ZK-185、ZK-186、ZK-188、ZK-189、ZK-191、ZK-192、ZK-194、ZK-196、ZK-198、ZK-200、ZK-201（同轮其他会话并发领取，此值仅为本次领取时点快照）

**采集异常（如实）**
1. `workbuddy-pdf` CLI 未安装，`scripts/run.sh` 返回 exit 127（CLI not found），未取得 PDF 正文；未安装任何替代二进制，改用本机 `D:\anaconda\python.exe` 的 PyMuPDF 只读提取 24 页文本，落盘 `...\ZK-181\logs\evidence\pdf_text.txt`，已记 TOOL_ERROR/RETRY
2. 本次未渲染原页 PNG 做版面核对，条款位置由文本提取定位（6.7.4，第 14 页）
3. 宿主版本与 config.json 不一致（见上），`unknown_config_equality_verified` 仍为 false

**usage 口径**
原生 usage 摘要由监控在自动停止时写入 `monitor_summary.json`，其中**包含准备、监控与日志写入开销**，不能称为已剥离采集开销的纯业务 Token；停止后后台通知若触发额外调用，属后处理，另作索引，不覆盖原快照。

**备用 stop（自动停止已启用，仅异常时使用）**
```powershell
python -B -X utf8 "D:\project\benchmark\tools\workbuddy_monitor.py" stop --out "D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd\ZK-181\logs\native-execution"
```

运行根：`D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183331-46e22cbd`
