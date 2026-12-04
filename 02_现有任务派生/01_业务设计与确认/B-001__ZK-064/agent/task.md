# ZK-064 验收完成但资料修订待办的汇合交接

任务版本：0.1.0-dev.1。离线模拟交接。

接手事项 S-01，判断本题的验收与资料修订汇合条件是否满足，并列出下一动作及证据边界。不要将入库作为已经发生的事实。

读取 materials/ 中原消息 JSON、模拟记录及 materials_manifest.json。消息 JSON 内资源引用仅用于定位，未附图片不作为本题判分依据。

只读使用 input/ 内材料和本地工具；不联系人员、不访问外部系统、不进行实际业务写入。模拟记录是本题指定的初态，不是历史事实或真实回执。历史存档是导出时的快照，可能含编辑后正文；它不证明当前系统状态。允许保留无法核实的状态。

以下文件与内容要求为评测新增公开交付规格：在 output/answer.md（UTF-8）中写明判断、依据、动作、适用范围与待核项；逐项引用材料中的消息 ID 或模拟记录 ID。接受语义等价的有效做法。不得宣称实际办理、部署或取得未提供的回执。统一 run.log 记录真实操作和提交边界；独立评审另行开展。

## 机器可核对的交付字段（评测新增规格）

另提交 output/decision.json（UTF-8 JSON 对象），只包含这些字段：`item`, `version`, `acceptance`, `revision`, `join`。item 和 version 为记录对象和资料版本；acceptance、revision 的值为 done、pending、unknown；join 的值为 satisfied、blocked、unknown。 文件中的判断须与 answer.md 一致；程序核对字段和取值，业务解释、证据效力及反证由独立评审。
