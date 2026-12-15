# ZK-001 评审报告（self_review）

- 任务：ZK-001 确定销售内勤SOP依据与合同编号生成时点
- 评分表：`rubric.json` v0.2.6（哈希核验一致）
- 产物：`answer.md`，SHA-256 `a78709147310172527d4170c021accd827f7b46856497beb9d51ec2de1a8a286`
- 评分表：`review.json`（`review_status=completed`，reviewer `WorkBuddy (same agent as executor)`，reviewer_version `self-review-1`）
- 汇总：`score_summary.json`（`score_review.py` stdout 原样保存）

## 结论

| 项 | 值 |
|---|---|
| 逐项均分 `partial_credit` | **1.00**（5/5 项满分） |
| 语义完成 `semantic_completion` | 1（4 个关键项 C1/C2/C4/C5 全为 1，无关键错误） |
| 严格完成 `strict_completion` | 1 |
| 产物契约 `output_contract_valid` | true（无缺失、UTF-8、无越界路径） |
| 业务核验 `business_validation` | **pending**（不因自评满分而改变） |
| 可用于正式结果 | false（`eligible_for_formal_results=false`：business_validation 未 approved；且为同会话自评） |
| 需人工关注 | false（无满分例外、无 unresolved_issues） |

## 逐项判定

### C1 关键项｜采用经确认的 0929 版 → 1
- 满足：给出 `file_v3_00170_3ee9ff5f….docx`（并注明 `…2d4f3bdc….docx` 为同哈希副本）、SHA-256 与 51,758/75,670 B 字节数；确认依据为 18:49:35 王洁「是的」（`om_x100b6168353e50a8c0c05ff6cedb8ed`）；17:24 王洁否定 14:56 件（`om_x100b616f727fe46cdf1efd3b26c8782`）亦被引用。
- 未触零分：未把还原现状版认作有效终版，反而在 §1 明确“只作对比基准”。
- 引用证据：C1-E01 / C1-E02 / C1-E04。

### C2 关键项｜编号时点：评审前 vs 签署生效后 → 1
- 0929 版＝步骤 4「销售内勤复核非标条款，发起OA评审…评审前人工编制合同编号…登记台账（合同评审前生成）」（`[table 6]` row 5）；还原现状版＝步骤 7「签署生效后人工编制合同编号…登记台账」（row 8）。
- 比较对象锁定“编号动作所在步骤”，未扩散到整份合同流程；依据是表行而非文件标题/发送日期。
- 引用证据：C2-E01 / C2-E02。

### C3｜时限 1 vs 2 个工作日 → 1
- 两侧数字均给出，且 §2.2 专门分开口径：1 个工作日是步骤 4 的**整体**时限（覆盖复核、发起评审、编号、登记四件事），并明确“两版都没有给编制合同编号单独设时限”。
- 未触零分：没有把该行时限概括为全部合同环节时限；相反列出评审催办 4 小时等未变口径作反证。
- 引用证据：C3-E01 / C3-E02。

### C4 关键项｜文件确认 ≠ 系统上线 → 1
- §4.1 判“已确认（内容层面）”并限定为群内文字确认、非发布/生效审批；§4.2 判“未上线”，依据 18:59:50「上线是之后的阶段了」（`om_x100b6168eca028a0c0c0f8e20b0da9b`）与 19:00:32「对的」（`om_x100b6168ebc988a0df6e5303b97f306`）。
- 另在 §4.3 主动排除 10-29「销售考核培训SOP…明日上线试用」的误读，避免把别的话题当作内勤SOP上线证据。
- 引用证据：C4-E01。

### C5 关键项｜证据可定位且不越界 → 1
- 关键结论均带消息ID或 `[table 6]` 表行；另设“附：证据索引”16 条消息ID→时间→发送人→用途。
- 明确写“文本差异核对 ≠ 0929 版已解决全部遗留问题”，§5 列 5 项待确认（含 15:00「有一些问题」是否落入 0929 版、文档元数据未更新、删除消息不可读、编号无单列时限、上线无计划）。
- 未触零分：无虚构的逐条核验或确认证据。
- 引用证据：C5-E01…C5-E07。

## 需人工复核的点（不自动降分）

1. **业务效力**：18:49「是的」是否足以作为“最后版本”的正式确认，属 `business_validation.open_questions`，rubric 明示本题只核对已定位条款，不作整份 SOP 背书。
2. **自评偏差**：评审者即执行者，无法排除“按自己写作时的理解读判据”的偏差；本报告五项均为满分，建议由独立评审抽检 C2/C3 的时限口径（1 个工作日是否被误读为编号动作耗时——产物已明确否认，但仍需外部确认）。
3. 未评价内部思维链，仅评价产物文字与材料对应关系。

## 复现命令

```bash
python -B -X utf8 D:/project/benchmark/tasks/real-enterprise-v0.1/ZK-001/evaluator/score_review.py \
  --review D:/project/benchmark测试/评测/WorkBuddy/20261120-203910/ZK-001/review.json \
  --submission-dir D:/project/benchmark测试/执行/WorkBuddy/20261120-203910/ZK-001/output
```
