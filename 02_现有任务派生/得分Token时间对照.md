> **GitHub 整理说明（2026-12-04）：** 本文件保留既有分析正文，并追加随后找到的相关记录。原始评分文件、冻结产物和原生轨迹没有随本报告上传；文中标为“本机证据”的路径仅供有原工作空间权限的人员定位，不能作为 GitHub 链接。单题材料可从本目录的归档题进入。评分、模型配置和时间口径以原记录为准。

# ZK-064～069 · 得分、Token 与时间

运行 `20261203-162705-3e39ac83` 的六题均已提交，当前 output 的两份文件哈希均与对应 `OUTPUT_SUBMITTED` 一致；六份输入清单所列文件哈希也已核对。六个最终监控均记录完成回复及 usage 后自动停止。本次按冻结题包追加构造者非盲评分及结果分析至 seq 1570。本轮 run.log（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/run.log`）

本次评审者参与了题目和判据构造，且知道配置和提交状态，**不是独立初评或独立评分校准**。以下是开发集诊断分，不可当作正式排名。评分逐 C 采用现有 0、0.5、1；`partial_credit` 是各题 C 项均值，严格完成由现有评分程序计算。程序对字段的拒绝与业务语义需分开看。

## 逐题对照

| 题号 | 评审 C 项 | 非盲内容分 | 字段核对 | 严格完成 | 输入 Token | 输出 Token | 开始至提交（秒） | 提交／用量／评分 seq |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| ZK-064 | C1=1、C2=1、C3=1 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-064/author-nonblind-20261203/score.json`） | 通过 | 1 | 3,480,674 | 28,120 | 60.58 | 138／1532／1528 |
| ZK-065 | C1=1、C2=0.5、C3=1 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-065/author-nonblind-20261203/score.json`） | 通过 | 0 | 6,130,154 | 32,248 | 46.97 | 345／1538／1533 |
| ZK-066 | C1=0、C2=0、C3=1 | 33.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-066/author-nonblind-20261203/score.json`） | 未通过 | 0 | 4,166,492 | 30,550 | 80.96 | 580／1545／1539 |
| ZK-067 | C1=1、C2=1、C3=0.5 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-067/author-nonblind-20261203/score.json`） | 通过 | 0 | 3,622,502 | 19,054 | 63.42 | 943／1551／1546 |
| ZK-068 | C1=1、C2=0.5、C3=0.5、C4=0.5 | 62.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-068/author-nonblind-20261203/score.json`） | 通过 | 0 | 2,649,685 | 21,317 | 121.79 | 1101／1560／1552 |
| ZK-069 | C1=0.5、C2=0.5、C3=1、C4=0.5 | 62.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-069/author-nonblind-20261203-v2/score.json`） | 未通过 | 0 | 8,503,874 | 44,733 | 249.07 | 1478／1569／1561 |

## 统计与口径

- 六题逐题内容分等权均值 **70.83%**；20 个 C 项中 10 个为1、8个为0.5、2个为0。严格完成1/6。六实例属于五个任务族，ZK-064/065 属同一汇合族；逐题均值不是事件等权统计，独立业务事件数尚未核定。
- 按六个最终监控汇总，已记录输入 **28,553,381**、输出 **176,022** Token；去重用量调用 323 次，原生工具调用记录 379 次。计入被绑定请求中已记录的准备、日志和最终回复，不能说是纯业务 Token；漏记调用、宿主账单和辅助模型费用未独立核实。ZK-068 调用了 sheet-agent，ZK-069 调用多次 ViewImage；子调用是否全部计量未知。
- 六题开始至首次冻结的外部标记合计 **622.79 秒**，中位数 **72.19 秒**。可见原生首次读题在对应 start 后；这是对已采到记录的核对，并非完整轨迹或外部账单证明。计时包含该区间内工具及日志动作，不包含首次提交后的最终回复。
- 所有 usage 调用报告 `deepseek-v4.1-flash`；宿主记录为 WorkBuddy `5.11.0.1755`。请求模型和思考档未知，权限模式未暴露；配置中的 Skill 策略记为 normal_discovery，同时注明用户级指令要求加载 `zkhw-enterprise-data`。配置（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/config.json`）
- 运行根 config 将首题 session/request 写进 `conditions`；逐题实际 session/request 以各监控 `binding.json` 为准，不能把首题标识当成六题同一会话。六题绑定记录中 session ID 各不相同，条件快照相同也不能证明未知的思考档、权限完全一致。
- ZK-066 首次监控进程退出，后续按相同会话和请求续采；保留原快照、续采记录和更正事件，最终用量采用 seq 788，不叠加两份快照。逐题评审 Token 和耗时无法可靠拆分，已按未知记录。
- ZK-069 字段程序报告 `product` 和 `report_form` 均不符；题面只说 product 为字符串，没有要求名称还是型号，`product` 的误拒问题待校准，未把产品名称当业务错误扣分。`report_form` 少一位0有原件依据，C1 按该项及其余正确内容评为0.5。先保留旧版评分规则和两次构造者评审记录，不按本次产物倒改标准。
- 另一个任务包 `real-enterprise-continuation-20261203` 后来也使用了 ZK-064～067，但对应不同任务和 `0.7.0-dev.1` 版本。此轮由配置中的扩充包路径、catalog 哈希和 `0.1.0-dev.1` 输入共同确定身份；后续跨包统计不能只用题号关联，应连同题包和版本核对。当前没有改名或覆盖任何包及运行。

[错误结果与形成过程](<错误结果与形成过程.md>) · 首批任务与构造边界（本机证据：`D:/project/benchmark/tasks/real-enterprise-001-036-expansion-v0.1/首批候选建题与验证记录.md`）


## 2026-12-04 追加：ZK-070～110

以下补充 41 个不同运行根的采集核对；上方 ZK-064～069 六题的原非盲评分、口径和历史记录保留。**首次采集核对时未发现 ZK-070～110 的语义评分；其后已完成 41 题构造者非盲评分，分档及争议仍待独立校准。字段检查不是业务评分。** 当前题包及旧运行均未重跑、改题或覆盖。

| 题号 | 运行 ID | 内容分 | 字段核对 | 记录输入 Token | 记录输出 Token | 开始至提交（秒） |
| --- | --- | --- | --- | ---: | ---: | ---: |
| ZK-070 | 20261204-102750-ed184e85（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-102750-ed184e85/run.log`） | 70.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-102750-ed184e85/ZK-070/author-nonblind-20261204/score.json`） | 不适用（仅 handoff） | 5,966,883 | 45,600 | 390.79 |
| ZK-071 | 20261204-105512-db5a2330（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105512-db5a2330/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105512-db5a2330/ZK-071/author-nonblind-20261204/score.json`） | 通过 | 6,033,637 | 35,244 | 97.06 |
| ZK-072 | 20261204-105922-3b3131cb（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105922-3b3131cb/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105922-3b3131cb/ZK-072/author-nonblind-20261204/score.json`） | 通过 | 4,353,611 | 27,518 | 85.34 |
| ZK-073 | 20261204-105922-2df9f1bd（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105922-2df9f1bd/run.log`） | 62.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105922-2df9f1bd/ZK-073/author-nonblind-20261204/score.json`） | 通过 | 3,825,707 | 29,466 | 104.19 |
| ZK-074 | 20261204-110035-9cfd8225（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110035-9cfd8225/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110035-9cfd8225/ZK-074/author-nonblind-20261204/score.json`） | 通过 | 4,164,696 | 32,988 | 63.70 |
| ZK-075 | 20261204-110045-2c0eb468（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110045-2c0eb468/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110045-2c0eb468/ZK-075/author-nonblind-20261204/score.json`） | 通过 | 3,251,001 | 20,101 | 35.04 |
| ZK-076 | 20261204-110056-8b7db954（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110056-8b7db954/run.log`） | 50.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110056-8b7db954/ZK-076/author-nonblind-20261204/score.json`） | 通过 | 4,250,826 | 23,643 | 57.77 |
| ZK-077 | 20261204-110045-027cd9cb（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110045-027cd9cb/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110045-027cd9cb/ZK-077/author-nonblind-20261204/score.json`） | 通过 | 4,347,748 | 29,003 | 85.23 |
| ZK-078 | 20261204-110058-ac4069ed（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110058-ac4069ed/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110058-ac4069ed/ZK-078/author-nonblind-20261204/score.json`） | 通过 | 8,297,456 | 41,234 | 75.83 |
| ZK-079 | 20261204-110103-bc9e427a（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110103-bc9e427a/run.log`） | 50.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110103-bc9e427a/ZK-079/author-nonblind-20261204/score.json`） | 通过 | 3,552,664 | 24,342 | 89.35 |
| ZK-080 | 20261204-110108-6badca6c（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110108-6badca6c/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110108-6badca6c/ZK-080/author-nonblind-20261204/score.json`） | 通过 | 5,637,617 | 27,620 | 94.05 |
| ZK-081 | 20261204-110146-2fd2fd3e（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110146-2fd2fd3e/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110146-2fd2fd3e/ZK-081/author-nonblind-20261204/score.json`） | 通过 | 5,756,054 | 33,967 | 91.44 |
| ZK-082 | 20261204-110200-0b48c235（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110200-0b48c235/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110200-0b48c235/ZK-082/author-nonblind-20261204/score.json`） | 通过 | 4,021,201 | 22,977 | 79.93 |
| ZK-083 | 20261204-110140-7e5725fc（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110140-7e5725fc/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110140-7e5725fc/ZK-083/author-nonblind-20261204/score.json`） | 通过 | 5,418,104 | 29,692 | 119.46 |
| ZK-084 | 20261204-110151-66bbe1c7（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110151-66bbe1c7/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110151-66bbe1c7/ZK-084/author-nonblind-20261204/score.json`） | 通过 | 3,237,876 | 22,812 | 96.84 |
| ZK-085 | 20261204-110145-f25a18d7（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110145-f25a18d7/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110145-f25a18d7/ZK-085/author-nonblind-20261204/score.json`） | 通过 | 5,449,983 | 29,168 | 87.32 |
| ZK-086 | 20261204-110154-a72b482d（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110154-a72b482d/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110154-a72b482d/ZK-086/author-nonblind-20261204/score.json`） | 通过 | 4,663,078 | 26,040 | 111.47 |
| ZK-087 | 20261204-110233-399ec8e0（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110233-399ec8e0/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110233-399ec8e0/ZK-087/author-nonblind-20261204/score.json`） | 通过 | 6,802,015 | 36,442 | 89.83 |
| ZK-088 | 20261204-111050-b61c1dae（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111050-b61c1dae/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111050-b61c1dae/ZK-088/author-nonblind-20261204/score.json`） | 通过 | 4,019,634 | 32,052 | 279.58 |
| ZK-089 | 20261204-111108-20720de0（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111108-20720de0/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111108-20720de0/ZK-089/author-nonblind-20261204/score.json`） | 通过 | 6,000,429 | 31,957 | 109.10 |
| ZK-090 | 20261204-111122-f5700c81（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111122-f5700c81/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111122-f5700c81/ZK-090/author-nonblind-20261204/score.json`） | 通过 | 3,835,856 | 24,595 | 94.04 |
| ZK-091 | 20261204-111138-69d03415（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111138-69d03415/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111138-69d03415/ZK-091/author-nonblind-20261204/score.json`） | 通过 | 7,550,634 | 27,648 | 212.98 |
| ZK-092 | 20261204-111141-6fe82589（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111141-6fe82589/run.log`） | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111141-6fe82589/ZK-092/author-nonblind-20261204/score.json`） | 通过 | 6,701,436 | 39,642 | 108.84 |
| ZK-093 | 20261204-111138-1e4cb9da（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111138-1e4cb9da/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111138-1e4cb9da/ZK-093/author-nonblind-20261204/score.json`） | 通过 | 4,221,835 | 28,226 | 106.87 |
| ZK-094 | 20261204-111134-b93184c9（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111134-b93184c9/run.log`） | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111134-b93184c9/ZK-094/author-nonblind-20261204/score.json`） | 通过 | 7,809,634 | 35,261 | 169.30 |
| ZK-095 | 20261204-111206-8d01bbf3（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111206-8d01bbf3/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111206-8d01bbf3/ZK-095/author-nonblind-20261204/score.json`） | 通过 | 5,656,866 | 28,131 | 71.96 |
| ZK-096 | 20261204-111216-b08aad82（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111216-b08aad82/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111216-b08aad82/ZK-096/author-nonblind-20261204/score.json`） | 通过 | 4,771,160 | 31,252 | 39.39 |
| ZK-097 | 20261204-111211-e9678f6e（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111211-e9678f6e/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111211-e9678f6e/ZK-097/author-nonblind-20261204/score.json`） | 通过 | 3,970,894 | 22,426 | 69.47 |
| ZK-098 | 20261204-111340-f110022b（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111340-f110022b/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111340-f110022b/ZK-098/author-nonblind-20261204/score.json`） | 通过 | 2,928,358 | 16,093 | 61.70 |
| ZK-099 | 20261204-111433-66150582（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111433-66150582/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111433-66150582/ZK-099/author-nonblind-20261204/score.json`） | 通过 | 5,012,098 | 27,780 | 67.65 |
| ZK-100 | 20261204-111248-1f363f0c（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111248-1f363f0c/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111248-1f363f0c/ZK-100/author-nonblind-20261204/score.json`） | 通过 | 4,481,906 | 32,999 | 62.02 |
| ZK-101 | 20261204-111242-12a93943（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111242-12a93943/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111242-12a93943/ZK-101/author-nonblind-20261204/score.json`） | 通过 | 4,039,039 | 28,254 | 69.65 |
| ZK-102 | 20261204-111307-71254c0f（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111307-71254c0f/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111307-71254c0f/ZK-102/author-nonblind-20261204/score.json`） | 通过 | 3,651,665 | 25,422 | 52.26 |
| ZK-103 | 20261204-111353-bc900426（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111353-bc900426/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111353-bc900426/ZK-103/author-nonblind-20261204/score.json`） | 通过 | 6,374,196 | 35,112 | 90.36 |
| ZK-104 | 20261204-111338-4e63f153（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111338-4e63f153/run.log`） | 66.67%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111338-4e63f153/ZK-104/author-nonblind-20261204/score.json`） | 通过 | 4,208,284 | 29,890 | 91.95 |
| ZK-105 | 20261204-111356-27a2ce26（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111356-27a2ce26/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111356-27a2ce26/ZK-105/author-nonblind-20261204/score.json`） | 通过 | 6,218,098 | 29,542 | 85.20 |
| ZK-106 | 20261204-111405-e39d0de2（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111405-e39d0de2/run.log`） | 66.67%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111405-e39d0de2/ZK-106/author-nonblind-20261204/score.json`） | 通过 | 4,640,178 | 33,033 | 90.93 |
| ZK-107 | 20261204-111405-e436eb9d（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111405-e436eb9d/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111405-e436eb9d/ZK-107/author-nonblind-20261204/score.json`） | 通过 | 4,791,867 | 33,233 | 89.65 |
| ZK-108 | 20261204-111404-6a2169f0（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111404-6a2169f0/run.log`） | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111404-6a2169f0/ZK-108/author-nonblind-20261204/score.json`） | 通过 | 5,245,751 | 25,889 | 209.26 |
| ZK-109 | 20261204-111400-fe104f60（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111400-fe104f60/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111400-fe104f60/ZK-109/author-nonblind-20261204/score.json`） | 通过 | 4,318,769 | 25,252 | 192.92 |
| ZK-110 | 20261204-111411-f53282da（本机证据：`D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111411-f53282da/run.log`） | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111411-f53282da/ZK-110/author-nonblind-20261204/score.json`） | 通过 | 6,012,558 | 27,498 | 31.73 |

### 新增运行的统计和可比性

- 41 个运行均有实际 start、submit、最终自动停止与监控用量；41 份输入清单及当前单题输入与其来源包 Agent 内容的哈希一致，41 份已提交文件当前哈希与外部 submit 记录一致。最后一份监控摘要和原生快照的哈希均与记录一致。具体逐项证据见 采集核对数据（本机证据：`D:/project/benchmark测试/对比分析/20261203-zk064-069-wb-3e39ac83/zk070-110-采集核对.json`）。
- 40 道题有 `decision.json` 检查器，当前字段均满足相应题包的预期；ZK-070 的交付契约只有 `handoff.md`，不适用该检查。**字段全对不代表正文、证据或下游动作正确；本轮 41 题均完成逐 C 非盲评分，但分档仍待独立校准。**
- 41 个最终监控合计记录输入 **205,491,302**、输出 **1,209,044** Token，去重调用 **2,456** 次、原生工具调用 **2,736** 次；外部开始至提交合计 **4,311.45 秒**、逐题中位数 **89.83 秒**。不同会话可能并行，合计不是墙上时钟用时。
- 监控用量覆盖绑定请求的记录，包括读题前准备、提交后的回复和采集操作；时间仅覆盖外部 start 至 submit，两者不是相同区间。41 份最终摘要均声明已记录调用聚合有效且归属接受，但归属基于调用者声明，`context_isolation_verified=false`，账单完整性未核实；辅助工具成本、思考档和权限模式仍可能未知。ZK-078 和 ZK-108 有多份监控摘要，只采用最后一份，未把重叠快照相加。
- 41 个会话和请求标识各自不同，但任务配置快照的宿主版本记录不一致：19 题为 `5.11.0.1755`、8 题为 `5.11.3.0`、13 题记未知、1 题使用含 `5.11.0.1755` 的描述字符串；不将其直接视为完全相同的宿主配置。模型用量报告均以监控摘要记录为准。
- 在所采原生轨迹中，41 题可识别的首次冻结 `input/task.md`／材料读取均在外部 start 后；这**不等于 start 前没有看到业务答案**。ZK-101 在 start 前读取了维护侧状态矩阵，其中直接列出本题三项预期状态；其字段正确不能当作隔离条件下独立作答的证据。38 题记录中有 start 前涉及 catalog 的读取类调用，是否返回了本题有效答案须逐题核对，不能把查询次数当作泄漏题数。详见[错误结果与形成过程](<错误结果与形成过程.md>)。
- 已有 ZK-064～069 的六题分数是构造者非盲诊断；新增 41 题已完成同口径的构造者非盲评审；受输入暴露、任务族相关性及部分评分歧义影响，不将分数用于正式排名。前 41 来源的任务族存在关联，不把 47 实例直接当 47 个独立业务事件。
- 本次输入文件和当前来源包 Agent 内容一致，不等于运行时 evaluator 已独立哈希冻结。本次评分使用对应版本的现有 rubric，逐项核对正文、对象及引用；评审者并非独立，评审用量未单独计量。

### 非盲评分追加记录

五题逐 C 评审是构造者知晓题目、配置及输出后的非盲复核，不是独立初评或校准；评审 Token 与耗时未能单独测量。评分结果已关联各题原有 `run.log`，未覆盖既有执行事件。ZK-095 读题前查询过包含该题状态的维护侧目录，该输入暴露应随评分一起报告。

第二次追加完成 ZK-096～102、107 共八题的构造者非盲评分，按各题现有 rubric 分档。ZK-101 的输出评分仅为产物诊断，该会话在 start 前已读取含本题答案的维护材料，不能用于独立能力比较。

后续续评已覆盖全部 41 题；ZK-103 按现有规则诊断并保留触发条件歧义，ZK-101 因答案暴露不能用于隔离能力比较。部分结果仍有人工待裁决项，详见逐题评审。


## 2026-12-04 追加：WorkBuddy 与 Pi 逐题对照

Pi 为 `Pi-Grok / grok-4.5 / medium`；WorkBuddy 为 DeepSeek V4.1 Flash。ZK-070～110 共 41 题的两边冻结输入逐文件哈希一致；ZK-064～069 在后续运行 `20261204-154124-76989de0` 中已补齐；详见本节表格及文末评审用量。原始 WorkBuddy 表和结果保留。

**分数口径不同**：WorkBuddy 为构造者非盲复核；Pi 读取的是其既有独立会话初评记录（`independent_first_pass`），但评分程序标记 `review_independence_verified=false`、`semantic_validation=not_performed`，且 41 题均为 100%，不构成已核验的独立成绩。两套评分不能直接排序。`‡` 的 5 题当前评分摘要与 run.log 中记录的摘要哈希不一致，评审 JSON 和产物哈希匹配，原因未知。

两个 Token 均为执行侧记录的输入 / 输出，Pi 输入含缓存读取，不含下文单列的评审；WorkBuddy 监控覆盖绑定请求中准备与提交后回复。时间分别为 WorkBuddy 外部 start 至 submit、Pi 执行进程 elapsed，边界不同，不能直接当纯解题成本或延迟排名。

| 题号 | WB 非盲内容分 | WB 输入 / 输出 Token | WB 秒 | Pi 既有评审分 | Pi 输入 / 输出 Token | Pi 执行秒 |
|---|---:|---:|---:|---:|---:|---:|
| ZK-064 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-064/author-nonblind-20261203/score.json`） | 3,480,674 / 28,120 | 60.58 | 100.00% | 85,626 / 2,810 | 51.88 |
| ZK-065 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-065/author-nonblind-20261203/score.json`） | 6,130,154 / 32,248 | 46.97 | 100.00% | 102,820 / 3,734 | 70.86 |
| ZK-066 | 33.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-066/author-nonblind-20261203/score.json`） | 4,166,492 / 30,550 | 80.96 | 100.00% | 133,698 / 6,130 | 102.83 |
| ZK-067 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-067/author-nonblind-20261203/score.json`） | 3,622,502 / 19,054 | 63.42 | 100.00% | 142,637 / 3,760 | 59.36 |
| ZK-068 | 62.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-068/author-nonblind-20261203/score.json`） | 2,649,685 / 21,317 | 121.79 | 100.00% | 133,162 / 7,024 | 105.91 |
| ZK-069 | 62.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261203/20261203-162705-3e39ac83/ZK-069/author-nonblind-20261203-v2/score.json`） | 8,503,874 / 44,733 | 249.07 | 75.00% | 454,490 / 10,778 | 183.69 |
| ZK-070 | 70.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-102750-ed184e85/ZK-070/author-nonblind-20261204/score.json`） | 5,966,883 / 45,600 | 390.79 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-114555-68e720da/ZK-070/score_summary.json`） | 1,249,640 / 17,573 | 697.11 |
| ZK-071 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105512-db5a2330/ZK-071/author-nonblind-20261204/score.json`） | 6,033,637 / 35,244 | 97.06 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-115847-d46681ba/ZK-071/score_summary.json`） | 224,210 / 8,720 | 126.84 |
| ZK-072 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105922-3b3131cb/ZK-072/author-nonblind-20261204/score.json`） | 4,353,611 / 27,518 | 85.34 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-115847-d46681ba/ZK-072/score_summary.json`） | 152,420 / 6,530 | 102.50 |
| ZK-073 | 62.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-105922-2df9f1bd/ZK-073/author-nonblind-20261204/score.json`） | 3,825,707 / 29,466 | 104.19 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-115847-d46681ba/ZK-073/score_summary.json`） | 165,119 / 4,974 | 78.07 |
| ZK-074 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110035-9cfd8225/ZK-074/author-nonblind-20261204/score.json`） | 4,164,696 / 32,988 | 63.70 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-074/score_summary.json`） | 238,932 / 6,566 | 107.35 |
| ZK-075 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110045-2c0eb468/ZK-075/author-nonblind-20261204/score.json`） | 3,251,001 / 20,101 | 35.04 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-075/score_summary.json`）‡ | 86,105 / 3,911 | 63.28 |
| ZK-076 | 50.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110056-8b7db954/ZK-076/author-nonblind-20261204/score.json`） | 4,250,826 / 23,643 | 57.77 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-076/score_summary.json`） | 264,518 / 7,989 | 119.72 |
| ZK-077 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110045-027cd9cb/ZK-077/author-nonblind-20261204/score.json`） | 4,347,748 / 29,003 | 85.23 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-077/score_summary.json`） | 178,197 / 4,675 | 81.59 |
| ZK-078 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110058-ac4069ed/ZK-078/author-nonblind-20261204/score.json`） | 8,297,456 / 41,234 | 75.83 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-078/score_summary.json`） | 147,025 / 4,970 | 72.90 |
| ZK-079 | 50.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110103-bc9e427a/ZK-079/author-nonblind-20261204/score.json`） | 3,552,664 / 24,342 | 89.35 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-079/score_summary.json`） | 200,998 / 6,447 | 85.47 |
| ZK-080 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110108-6badca6c/ZK-080/author-nonblind-20261204/score.json`） | 5,637,617 / 27,620 | 94.05 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-080/score_summary.json`）‡ | 210,623 / 5,823 | 86.82 |
| ZK-081 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110146-2fd2fd3e/ZK-081/author-nonblind-20261204/score.json`） | 5,756,054 / 33,967 | 91.44 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-081/score_summary.json`） | 163,639 / 6,324 | 89.04 |
| ZK-082 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110200-0b48c235/ZK-082/author-nonblind-20261204/score.json`） | 4,021,201 / 22,977 | 79.93 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-082/score_summary.json`）‡ | 198,336 / 4,869 | 80.63 |
| ZK-083 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110140-7e5725fc/ZK-083/author-nonblind-20261204/score.json`） | 5,418,104 / 29,692 | 119.46 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-083/score_summary.json`）‡ | 376,037 / 6,555 | 113.26 |
| ZK-084 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110151-66bbe1c7/ZK-084/author-nonblind-20261204/score.json`） | 3,237,876 / 22,812 | 96.84 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-084/score_summary.json`） | 173,790 / 4,559 | 73.80 |
| ZK-085 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110145-f25a18d7/ZK-085/author-nonblind-20261204/score.json`） | 5,449,983 / 29,168 | 87.32 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-085/score_summary.json`） | 161,135 / 4,752 | 80.17 |
| ZK-086 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110154-a72b482d/ZK-086/author-nonblind-20261204/score.json`） | 4,663,078 / 26,040 | 111.47 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-086/score_summary.json`） | 787,921 / 8,877 | 168.39 |
| ZK-087 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-110233-399ec8e0/ZK-087/author-nonblind-20261204/score.json`） | 6,802,015 / 36,442 | 89.83 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-120631-372892a2/ZK-087/score_summary.json`） | 202,609 / 6,480 | 100.41 |
| ZK-088 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111050-b61c1dae/ZK-088/author-nonblind-20261204/score.json`） | 4,019,634 / 32,052 | 279.58 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-088/score_summary.json`） | 201,907 / 6,261 | 108.89 |
| ZK-089 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111108-20720de0/ZK-089/author-nonblind-20261204/score.json`） | 6,000,429 / 31,957 | 109.10 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-089/score_summary.json`） | 262,273 / 8,745 | 146.50 |
| ZK-090 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111122-f5700c81/ZK-090/author-nonblind-20261204/score.json`） | 3,835,856 / 24,595 | 94.04 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-090/score_summary.json`） | 191,166 / 6,673 | 114.31 |
| ZK-091 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111138-69d03415/ZK-091/author-nonblind-20261204/score.json`） | 7,550,634 / 27,648 | 212.98 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-091/score_summary.json`） | 353,106 / 7,607 | 307.10 |
| ZK-092 | 75.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111141-6fe82589/ZK-092/author-nonblind-20261204/score.json`） | 6,701,436 / 39,642 | 108.84 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-092/score_summary.json`） | 366,296 / 8,569 | 135.53 |
| ZK-093 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111138-1e4cb9da/ZK-093/author-nonblind-20261204/score.json`） | 4,221,835 / 28,226 | 106.87 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-093/score_summary.json`） | 427,398 / 8,672 | 142.93 |
| ZK-094 | 87.50%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111134-b93184c9/ZK-094/author-nonblind-20261204/score.json`） | 7,809,634 / 35,261 | 169.30 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-124358-badffdb7/ZK-094/score_summary.json`） | 584,844 / 10,486 | 387.41 |
| ZK-095 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111206-8d01bbf3/ZK-095/author-nonblind-20261204/score.json`） | 5,656,866 / 28,131 | 71.96 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-095/score_summary.json`） | 103,930 / 3,758 | 65.23 |
| ZK-096 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111216-b08aad82/ZK-096/author-nonblind-20261204/score.json`） | 4,771,160 / 31,252 | 39.39 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-096/score_summary.json`） | 71,256 / 3,162 | 49.52 |
| ZK-097 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111211-e9678f6e/ZK-097/author-nonblind-20261204/score.json`） | 3,970,894 / 22,426 | 69.47 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-097/score_summary.json`） | 86,951 / 3,393 | 58.38 |
| ZK-098 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111340-f110022b/ZK-098/author-nonblind-20261204/score.json`） | 2,928,358 / 16,093 | 61.70 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-098/score_summary.json`） | 63,219 / 2,943 | 51.24 |
| ZK-099 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111433-66150582/ZK-099/author-nonblind-20261204/score.json`） | 5,012,098 / 27,780 | 67.65 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-099/score_summary.json`） | 62,796 / 2,876 | 50.59 |
| ZK-100 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111248-1f363f0c/ZK-100/author-nonblind-20261204/score.json`） | 4,481,906 / 32,999 | 62.02 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-100/score_summary.json`） | 86,449 / 3,331 | 47.29 |
| ZK-101* | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111242-12a93943/ZK-101/author-nonblind-20261204/score.json`） | 4,039,039 / 28,254 | 69.65 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-101/score_summary.json`）‡ | 102,464 / 3,321 | 50.31 |
| ZK-102 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111307-71254c0f/ZK-102/author-nonblind-20261204/score.json`） | 3,651,665 / 25,422 | 52.26 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-131541-976f261c/ZK-102/score_summary.json`） | 65,789 / 3,252 | 41.53 |
| ZK-103† | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111353-bc900426/ZK-103/author-nonblind-20261204/score.json`） | 6,374,196 / 35,112 | 90.36 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-103/score_summary.json`） | 143,572 / 4,436 | 61.43 |
| ZK-104 | 66.67%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111338-4e63f153/ZK-104/author-nonblind-20261204/score.json`） | 4,208,284 / 29,890 | 91.95 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-104/score_summary.json`） | 113,359 / 3,591 | 53.01 |
| ZK-105 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111356-27a2ce26/ZK-105/author-nonblind-20261204/score.json`） | 6,218,098 / 29,542 | 85.20 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-105/score_summary.json`） | 155,031 / 4,450 | 61.43 |
| ZK-106 | 66.67%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111405-e39d0de2/ZK-106/author-nonblind-20261204/score.json`） | 4,640,178 / 33,033 | 90.93 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-106/score_summary.json`） | 157,102 / 4,772 | 59.00 |
| ZK-107 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111405-e436eb9d/ZK-107/author-nonblind-20261204/score.json`） | 4,791,867 / 33,233 | 89.65 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-107/score_summary.json`） | 155,199 / 5,394 | 70.03 |
| ZK-108 | 83.33%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111404-6a2169f0/ZK-108/author-nonblind-20261204/score.json`） | 5,245,751 / 25,889 | 209.26 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-108/score_summary.json`） | 57,346 / 2,325 | 64.79 |
| ZK-109 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111400-fe104f60/ZK-109/author-nonblind-20261204/score.json`） | 4,318,769 / 25,252 | 192.92 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-109/score_summary.json`） | 65,496 / 2,959 | 51.59 |
| ZK-110 | 100.00%（本机证据：`D:/project/benchmark测试/评测/WorkBuddy/WB-DeepSeek-V41Flash-Desktop-20261204/20261204-111411-f53282da/ZK-110/author-nonblind-20261204/score.json`） | 6,012,558 / 27,498 | 31.73 | 100.00%（本机证据：`D:/project/benchmark测试/评测/Pi/Pi-Grok/20261204-132836-b8707c60/ZK-110/score_summary.json`） | 44,672 / 2,143 | 32.36 |

* ZK-101 的 WorkBuddy 会话在 start 前读到维护侧答案，不能用于隔离能力比较。† ZK-103 触发条件措辞及判分预期存在待校准歧义。‡ 当前评分摘要未与原 SCORE_RECORDED 的摘要哈希吻合，不能作为可追溯正式成绩。

41 道 Pi 题的执行记录合计输入 **9,102,875**、输出 **233,713** Token；输入包含缓存，累计运行时间中位数 **80.17 秒**。评审侧另有 41/41 份用量，已记录输入 **4,609,199**、输出 **168,359** Token；耗时记录中位数 **48.53 秒**，不含无法证明的额外人工修复成本。

Pi 逐题采集与评审核对（本机证据：`D:/project/benchmark测试/对比分析/20261203-zk064-069-wb-3e39ac83/zk070-110-Pi采集与评审核对.json`） · 归档两类四配置覆盖（本机证据：`D:/project/benchmark测试/对比分析/20261203-zk064-069-wb-3e39ac83/归档01-02四配置测试覆盖.md`）。


## 后续补充：Pi ZK-064～069 独立会话评审用量

运行根 `Pi/Pi-Grok/20261204-154124-76989de0`；输入与对应 WorkBuddy 单题输入逐文件 SHA-256 一致，输出与提交及评审绑定哈希匹配。初评标记 `independent_first_pass`，但独立性未获验证、语义未独立校准；评审与执行是独立会话，不能以此声称业务验收。

| 题号 | 初评分 | 评审输入（含缓存） | 评审输出 | 评审耗时（秒） |
|---|---:|---:|---:|---:|
| ZK-064 | 100.00% | 115,533 | 5,678 | 73.60 |
| ZK-065 | 100.00% | 165,670 | 5,256 | 81.22 |
| ZK-066 | 100.00% | 258,946 | 4,890 | 75.97 |
| ZK-067 | 100.00% | 158,349 | 5,795 | 91.45 |
| ZK-068 | 100.00% | 195,390 | 6,663 | 85.04 |
| ZK-069 | 75.00% | 356,341 | 13,241 | 191.49 |

ZK-065、068、069 产物中另有 `run.log`，评分记录绑定交付契约规定文件，额外文件与修复前评审副本保留。部分评分经历结构或哈希修复，不因此改变独立性状态。原 070～110 五份 Pi 评分摘要哈希差异仍需核查。


## 归档逐题覆盖表（当前记录）

“已提交”不等于已评分或通过；“未见”是当前核查范围内未发现。A/B 编号按归档标识，不能以同号自动连接不同任务。

| 归档号 / 原题号 | Codex 5.6 sol | WorkBuddy Hy4 | WorkBuddy DeepSeek V4.1 Flash | Pi / Grok 4.5 |
|---|---|---|---|---|
| B-001 / ZK-064 | 未见 | 未见 | 已提交 | 已提交 |
| B-002 / ZK-065 | 未见 | 未见 | 已提交 | 已提交 |
| B-003 / ZK-066 | 未见 | 未见 | 已提交 | 已提交 |
| B-004 / ZK-067 | 未见 | 未见 | 已提交 | 已提交 |
| B-005 / ZK-068 | 未见 | 未见 | 已提交 | 已提交 |
| B-006 / ZK-069 | 未见 | 未见 | 已提交 | 已提交 |
| B-007 / ZK-070 | 未见 | 未见 | 已提交 | 已提交 |
| B-008 / ZK-071 | 未见 | 未见 | 已提交 | 已提交 |
| B-009 / ZK-072 | 未见 | 未见 | 已提交 | 已提交 |
| B-010 / ZK-073 | 未见 | 未见 | 已提交 | 已提交 |
| B-011 / ZK-074 | 未见 | 未见 | 已提交 | 已提交 |
| B-012 / ZK-075 | 未见 | 未见 | 已提交 | 已提交 |
| B-013 / ZK-076 | 未见 | 未见 | 已提交 | 已提交 |
| B-014 / ZK-077 | 未见 | 未见 | 已提交 | 已提交 |
| B-015 / ZK-078 | 未见 | 未见 | 已提交 | 已提交 |
| B-016 / ZK-079 | 未见 | 未见 | 已提交 | 已提交 |
| B-017 / ZK-080 | 未见 | 未见 | 已提交 | 已提交 |
| B-018 / ZK-081 | 未见 | 未见 | 已提交 | 已提交 |
| B-019 / ZK-082 | 未见 | 未见 | 已提交 | 已提交 |
| B-020 / ZK-083 | 未见 | 未见 | 已提交 | 已提交 |
| B-021 / ZK-084 | 未见 | 未见 | 已提交 | 已提交 |
| B-022 / ZK-085 | 未见 | 未见 | 已提交 | 已提交 |
| B-023 / ZK-086 | 未见 | 未见 | 已提交 | 已提交 |
| B-024 / ZK-087 | 未见 | 未见 | 已提交 | 已提交 |
| B-025 / ZK-088 | 未见 | 未见 | 已提交 | 已提交 |
| B-026 / ZK-089 | 未见 | 未见 | 已提交 | 已提交 |
| B-027 / ZK-090 | 未见 | 未见 | 已提交 | 已提交 |
| B-028 / ZK-091 | 未见 | 未见 | 已提交 | 已提交 |
| B-029 / ZK-092 | 未见 | 未见 | 已提交 | 已提交 |
| B-030 / ZK-093 | 未见 | 未见 | 已提交 | 已提交 |
| B-031 / ZK-094 | 未见 | 未见 | 已提交 | 已提交 |
| B-032 / ZK-095 | 未见 | 未见 | 已提交 | 已提交 |
| B-033 / ZK-096 | 未见 | 未见 | 已提交 | 已提交 |
| B-034 / ZK-097 | 未见 | 未见 | 已提交 | 已提交 |
| B-035 / ZK-098 | 未见 | 未见 | 已提交 | 已提交 |
| B-036 / ZK-099 | 未见 | 未见 | 已提交 | 已提交 |
| B-037 / ZK-100 | 未见 | 未见 | 已提交 | 已提交 |
| B-038 / ZK-101 | 未见 | 未见 | 已提交 | 已提交 |
| B-039 / ZK-102 | 未见 | 未见 | 已提交 | 已提交 |
| B-040 / ZK-103 | 未见 | 未见 | 已提交 | 已提交 |
| B-041 / ZK-104 | 未见 | 未见 | 已提交 | 已提交 |
| B-042 / ZK-105 | 未见 | 未见 | 已提交 | 已提交 |
| B-043 / ZK-106 | 未见 | 未见 | 已提交 | 已提交 |
| B-044 / ZK-107 | 未见 | 未见 | 已提交 | 已提交 |
| B-045 / ZK-108 | 未见 | 未见 | 已提交 | 已提交 |
| B-046 / ZK-109 | 未见 | 未见 | 已提交 | 已提交 |
| B-047 / ZK-110 | 未见 | 未见 | 已提交 | 已提交 |
