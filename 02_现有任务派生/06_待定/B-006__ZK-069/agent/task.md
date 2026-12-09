# ZK-069 采购验收与试运行样例证据交接

任务版本：0.1.1-dev.1。离线档案核查。

接手 ZKC1075S 采购封装品报告样例评审。先根据所给单据核对需求、验收、入库的对象和历史凭证链，再以核对结果确定试运行样例可引用的历史信息与须补取的本次记录，交付整改交接单。列明各项证据的对象、时间、数量口径和可证明范围，给出具体补证、复核和可作出的判断。

读取 materials/ 全部七个文件与哈希清单。所示资料是冻结档案；文件内提到但未提供的附件并不视为已取得。

只读使用 input/ 内材料和本地工具；不联系人员、不访问外部系统、不进行实际业务写入。历史存档是导出时的快照，可能含编辑后正文；它不证明当前系统状态。允许保留无法核实的状态。

以下文件与内容要求为评测新增公开交付规格：在 output/answer.md（UTF-8）中写明判断、依据、动作、适用范围与待核项；逐项引用支持判断的文件名及页码、表格或单元格位置。接受语义等价的有效做法。不得宣称实际办理、部署或取得未提供的回执。统一 run.log 记录真实操作和提交边界；独立评审另行开展。

## 机器可核对的交付字段（评测新增规格）

另提交 output/decision.json（UTF-8 JSON 对象），只包含这些字段：`product`, `batch`, `quantity`, `notice`, `report_form`, `report`, `sample_status`, `next_approval_evidence`。product、batch、notice、report_form、report 均为字符串；其中 product 填验收报告所列产品型号（不是产品名称）；quantity 为整数；sample_status 的值为 pending、complete、unknown；next_approval_evidence 表示本次应取得的审核证据，值为 current、historical、unknown。 文件中的判断须与 answer.md 一致；程序核对字段和取值，业务解释、证据效力及反证由独立评审。
