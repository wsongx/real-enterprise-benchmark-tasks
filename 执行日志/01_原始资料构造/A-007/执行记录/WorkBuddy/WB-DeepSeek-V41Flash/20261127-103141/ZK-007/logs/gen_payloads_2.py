import json, os, hashlib

ROOT = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141'
OUT = os.path.join(ROOT, 'ZK-007', 'logs', 'payloads')


def write(name, data):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return p


write('080_claim_recorded.json', {
    'claims': [
        {'claim_id': 'CL-01', 'statement': '平均办理用时 = 领取后到提交，不含领取耗时',
         'status': 'confirmed_by_both_sides', 'refs': ['om_x100b602ce17c1ca8c4ec99645c9b2ca', 'om_x100b602cfd040ca0cffd4170964f2aa', 'om_x100b602cffc780b8c0cc50b4e03a5e7']},
        {'claim_id': 'CL-02', 'statement': '看板 J33 为人员均值的平均，非按办理量加权；J 列底层为“天”小数、显示 h:mm:ss',
         'status': 'computed_from_workbook', 'refs': ['人员工作效率（看板）!J5:J31', '!J33', 'numFmtId=21']},
        {'claim_id': 'CL-03', 'statement': '应办次数 ≠ 已完成+待领取+办理中：27 行中 25 行成立，汪魁、赵宇两行不成立，汇总 769 vs 774',
         'status': 'computed_from_workbook', 'refs': ['!F33:I33', '!B20:I20', '!B26:I26']},
        {'claim_id': 'CL-04', 'statement': '严重超时完成列 M5:M31 全空，履职记录完整 Q5:R31 全空，逐人非工作时段 S5:T31 全空',
         'status': 'computed_from_workbook', 'refs': ['!M5:M31', '!Q5:R31', '!S5:T31']},
        {'claim_id': 'CL-05', 'statement': '老项目超时口径由“次数”（11-11 15:38）改为“节点数”（11-19 15:24），后者为最终表述',
         'status': 'confirmed_by_chat_timeline', 'refs': ['om_x100b6075f8cb98b4b4bc8837c28a1e3', 'om_x100b60de0d8c2080b0bac4b600f1b70', 'img_v3_0217j_5c7b014f-f358-444e-a591-a2512bb90a1g.jpg']},
        {'claim_id': 'CL-06', 'statement': '老项目标记为非必选、默认“新项目”、需手选，漏标即按新项目计',
         'status': 'confirmed_by_chat', 'refs': ['om_x100b60dfe9543484c49f2e6fe3136b4', 'om_x100b60dfe547b8a0dc09f509a0b05ac', 'om_x100b60de352d3ca4df05f10e698a288']},
        {'claim_id': 'CL-07', 'statement': '个人累计时长原型图自相矛盾：行合计 33 与合计工时 100 不符，饱和度 60% 与 100/100 不符',
         'status': 'observed_from_image', 'refs': ['img_v3_0217b_bf4b0fd7-31bb-440e-9bdb-f69a0b75735g.jpg', 'img_v3_0217b_771aa1d1-c474-4767-8ff1-cc85920b783g.jpg']},
        {'claim_id': 'CL-08', 'statement': '应出勤工时与工作饱和度不进系统，线下处理',
         'status': 'confirmed_by_chat', 'refs': ['om_x100b6077c76ff8acc4af3db0978e78d']},
        {'claim_id': 'CL-09', 'statement': '非工作时段起点两版：18:00（公司分析指标!D9）与 19:00（绩效考核规则!E7）',
         'status': 'computed_from_workbook', 'refs': ['公司分析指标!D9', '绩效考核规则!E7']},
        {'claim_id': 'CL-10', 'statement': '刘旭潮称合规/履职/一次通过率“暂时没有数据”，但看板 O/P 有值、Q/R 全空',
         'status': 'conflict_confirmed', 'refs': ['om_x100b60741e8e90a0c0ad5bd2a78cc6d', '!O5:P31', '!Q5:R31']},
        {'claim_id': 'CL-11', 'statement': '看板排名按平均用时降序，最慢者排第 1',
         'status': 'computed_from_workbook', 'refs': ['!B5:J31']},
        {'claim_id': 'CL-12', 'statement': '页面上线、8 人权限、新老项目可区分均为群内陈述，本次未实测',
         'status': 'reported_not_verified', 'refs': ['om_x100b60741e8e90a0c0ad5bd2a78cc6d', 'om_x100b60617c107ca4de1abbfc15f81e3', 'om_x100b60de0d8c2080b0bac4b600f1b70']},
    ],
    'output_locator': {'artifact': 'metric_spec.md', 'sections': ['2.1-2.9', '3（C-01..C-18）', '4', '5（V-01..V-12）', '6（Q-01..Q-13）', '7']},
    'note': '以上为文档中已写明的判断与其直接依据，不是自评分数',
})

write('090_task_end.json', {
    'outputs': [{'path': 'ZK-007/output/metric_spec.md', 'sha256': 'a51969d12f62cfb202f320f6596425b4ad368b407c4d9626649a39b0d955fe56',
                 'bytes': 37309, 'format': 'UTF-8 markdown'}],
    'submission_boundary': {'start_seq': 94, 'submit_seq': 194, 'elapsed_seconds': 209.1697188},
    'unfinished': [
        '未实测现网、未登录系统、未联网，所有上线状态仅为群内陈述转述',
        '9 张图片未逐张核对（11-10 页面设计图 4 张、铃铛截图 3 张、监控筛选 1 张、另有 1 张同批）',
        'materials/messages.json 未逐条比对，以 chat.md 为准',
        '人员名单仅抽样前 10 行（共 133 行），未做全量岗位映射',
        'C-15 部门指标缺列性质（未填充或设计不提供）未确认',
    ],
    'budget_status': {'wall_clock_minutes_limit': 30, 'wall_clock_used_minutes': 3.5,
                      'tool_calls_limit': 100, 'tool_calls_used_approx': 45,
                      'within_budget': True, 'host_enforced': None,
                      'note': '工具调用数为本次会话内可数的工具执行次数近似值，含准备、日志与读取；宿主未暴露计数接口'},
    'self_review': None,
    'self_review_note': '本会话不评审、不打分；评分与错误分析由独立 Judge 在冻结后另开上下文进行',
})

write('100_task_metrics.json', {
    'task_version': '0.3.0-dev.1',
    'execution': {
        'elapsed_seconds': {'value': 209.1697188,
                            'source': {'path': 'ZK-007/logs/native-execution（run.log seq 94/194）', 'locator': 'TASK_START seq94 → OUTPUT_SUBMITTED seq194'},
                            'scope': 'task_execution',
                            'missing_reason': None},
        'input_tokens': {'value': None,
                         'source': {'path': 'run.log', 'locator': '待 NATIVE_USAGE_SUMMARY'},
                         'scope': 'task_execution',
                         'missing_reason': '提交时点尚未取得会话级原生 usage 汇总；且该 usage 含监控准备、日志写入与最终回复，不能直接当作纯业务输入 Token'},
        'output_tokens': {'value': None,
                          'source': {'path': 'run.log', 'locator': '待 NATIVE_USAGE_SUMMARY'},
                          'scope': 'task_execution',
                          'missing_reason': '同上；无法在提交时拆分纯业务输出 Token'},
    },
    'evaluation': {
        'elapsed_seconds': {'value': None, 'source': {'path': None, 'locator': None}, 'scope': 'task_evaluation',
                            'missing_reason': '本会话不评审；独立 Judge 另开上下文，尚未发生'},
        'input_tokens': {'value': None, 'source': {'path': None, 'locator': None}, 'scope': 'task_evaluation',
                         'missing_reason': '评审未开始'},
        'output_tokens': {'value': None, 'source': {'path': None, 'locator': None}, 'scope': 'task_evaluation',
                          'missing_reason': '评审未开始'},
    },
    'measurement_note': '执行耗时取自外部真实边界标记（首次读题前 start、冻结输出时 submit），不含最终回复与评审。Token 待监控 stop 后的 NATIVE_USAGE_SUMMARY 单列，范围标为“含准备/日志/最终回复”，不冒充纯业务 Token。',
    'checkpoint_status': 'not_defined',
    'checkpoint_scores': [],
})

print('ok')
