# ZK-002 评测报告（self_review）

## 评审身份与限制
- 评审模式：self_review（同会话自评，产物冻结后由同一模型评审），**非独立验收**。
- 评审者：WorkBuddy（同会话自评）；评审版本：self_review-20261120；评审模型：claude-opus-6（与执行相同），思考强度未提供。
- 评分版本：0.2.6；rubric SHA-256 与初始化记录一致，无规则漂移。
- 评审仅给本题输入、冻结产物、当前rubric与中性要求；未读其他题评分或旧分数。
- 评测预算每题30分钟/100次调用（建议）；调用/Token/费用宿主未提供。

## 逐项结论（分数 / 来源 / 反证与理由）

### C1 — 1
- 理由：三处分别插入S-0027→S-0028、S-0050→S-0051、S-0073→S-0074，未合并为公共节点，原节点与关系保留。
- 来源证据ID：C1-E01, C1-E02
- 产物证据：`patch.json`（additions[0]）引文：“"after_id": "S-0027"”
- 产物证据：`patch.json`（additions[1]）引文：“"before_id": "S-0051"”

### C2 — 1
- 理由：新增步骤名称"线上库管员办出库，登记台账"、岗位"库管员（线上）"准确。
- 来源证据ID：C2-E01
- 产物证据：`patch.json`（additions[0].name）引文：“线上库管员办出库，登记台账”
- 产物证据：`patch.json`（additions[0].role）引文：“库管员（线上）”

### C3 — 1
- 理由：输入为《移库通知单》或《领料通知单》（或关系），输出为库房台账且ERP出库单截图（且关系），均来自10:53消息。
- 来源证据ID：C3-E01
- 产物证据：`patch.json`（additions[0].inputs）引文：“计划专员提供的《移库通知单》”
- 产物证据：`patch.json`（additions[0].outputs）引文：“ERP出库单截图”
- 产物证据：`change_plan.md`（五、或且关系）引文：“二选一”

### C4 — 1
- 理由：周期1天；approval_required=false，依据"直接下一步即可"，未引入无依据审批。
- 来源证据ID：C4-E01, C4-E02
- 产物证据：`patch.json`（additions[0].duration_days）引文：“"duration_days": 1”
- 产物证据：`patch.json`（additions[0].approval_required）引文：“"approval_required": false”

### C5 — 1
- 理由：未确认字段（部门、表单字段、岗位映射、自定ID）放notes标待确认，未把其他未确认需求一并实施。
- 来源证据ID：C5-E01, C5-E02
- 产物证据：`patch.json`（notes.pending_confirmation）引文：“映射表未在本题材料中”
- 产物证据：`change_plan.md`（六、待确认事项）引文：“待确认”

## 程序结果
- strict_completion=1；semantic_completion=1；partial_credit=1.0000。
- output_contract_valid=True；errors=[]。
- 产物哈希与提交时一致（评测前后未变化）；business_validation 保持 pending。

## 未决问题与未查内容

- 无评分表格内的待裁决分歧。
- 评审备注：self_review；patch.json必填字段齐全，3条additions；jsonschema未安装，用手工字段校验。
- 未查：其他Agent结果、历史分数、校准案例均未读取；无真实业务系统/人员可核验，business_validation未做。
