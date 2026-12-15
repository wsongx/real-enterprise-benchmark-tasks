import hashlib, json, os

ROOT = r'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash\20261127-103141'
TASK = os.path.join(ROOT, 'ZK-007')
IN = os.path.join(TASK, 'input')
OUT = os.path.join(ROOT, 'ZK-007', 'logs', 'payloads')
os.makedirs(OUT, exist_ok=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def write(name, data):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return p


MATS = []
man = json.load(open(os.path.join(IN, 'materials_manifest.json'), encoding='utf-8'))
for m in man:
    MATS.append({
        'path': m['path'],
        'sha256': m['sha256'],
        'size_bytes': m['size_bytes'],
        'message_id': m.get('message_id'),
        'label': m.get('label'),
        'temporal_status': m.get('temporal_status'),
    })

write('010_config_snapshot.json', {
    'config_ref': {'path': os.path.join(ROOT, 'config.json'), 'sha256': sha(os.path.join(ROOT, 'config.json'))},
    'config_id': 'WB-DeepSeek-V41Flash',
    'config_label_note': 'config_id 为实验条件标签，不冒充宿主实际模型 ID',
    'agent_name': 'WorkBuddy',
    'host_version': '5.11.0.1755',
    'host_build': '7ba857670bbd606d70a2d1f54f08e678229d0caf',
    'host_version_source': r'C:\Users\Admin\.workbuddypro\last-launch.json',
    'session_id': 'd8374c40-acf5-4454-8327-69771b7a9051',
    'native_file': r'C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-11-27-10-30-58\d8374c40-acf5-4454-8327-69771b7a9051.jsonl',
    'model': {
        'selected_label': 'DeepSeek-V4.1-Flash',
        'selected_label_source': '宿主会话声明（系统提示内模型说明），非原生记录',
        'request_model_id': None,
        'request_model_id_missing_reason': '会话开始阶段原生 JSONL 无 assistant 调用，未暴露请求模型 ID',
        'effective_model_id': None,
        'effective_model_id_missing_reason': '原生记录未在开始阶段暴露生效模型 ID',
    },
    'thinking_strength': None,
    'thinking_strength_missing_reason': '宿主界面未在原生记录中暴露思考档位，未估算',
    'tools': {
        'builtin_exposed': ['Read', 'Write', 'Edit', 'Glob', 'Grep', 'Bash', 'PowerShell', 'Skill', 'Agent',
                            'WebSearch', 'WebFetch', 'Task*', 'present_files', 'show_widget', 'automation_update',
                            'AskUserQuestion', 'ToolSearch', 'DeferExecuteTool', 'A2A*'],
        'mcp_connected': ['feishu'],
        'permission_mode': None,
        'permission_mode_missing_reason': '未取得可验证的权限模式字段',
    },
    'budget': {'wall_clock_minutes': 30, 'tool_calls': 100, 'host_enforced': None,
               'host_enforced_missing_reason': '宿主未暴露强制预算开关，预算为执行者自律上限'},
    'isolation': {'mount_level': False,
                  'note': '业务访问范围声明为本题 input；无挂载级隔离，目录分开不等于强隔离'},
    'recorded_at_note': 'config.json 在 mark start 前写入；本条日志事件在首次材料读取之后追加，event_at 未知，logged_at 为实际写入时间',
})

write('020_input_snapshot.json', {
    'task_version': '0.3.0-dev.1',
    'task_set': 'real-enterprise-v0.3',
    'task_set_version': '0.3.0-dev.2',
    'task_md': {'path': 'ZK-007/input/task.md', 'sha256': sha(os.path.join(IN, 'task.md'))},
    'manifest': {'path': 'ZK-007/input/materials_manifest.json', 'sha256': sha(os.path.join(IN, 'materials_manifest.json'))},
    'material_count': len(MATS),
    'materials': MATS,
    'archive_scope': {'window': '0-based index [(0, 82)] 末端不含', 'last_message_at': '2026-11-20T12:05:38.056+08:00',
                      'temporal_status': 'exported_archive_not_historical_t0',
                      'source': 'materials/存档说明.md'},
    'reused_previous_session': False,
    'extra_context': ['本轮执行说明文档（操作要求）', '监控采集说明（操作要求）', '运行日志格式协议'],
    'export_command': r'python -B -X utf8 D:\project\benchmark\tasks\real-enterprise-v0.3\prepare_task.py ZK-007 --out "<运行根>\ZK-007\input"',
    'note': '未复用任何历史会话；未读取其他题正文、旧答案、evaluator 或评分资料',
})

write('030_skill_catalog.json', {
    'visibility_evidence': ['会话技能清单（Skill 工具 available_skills）', r'C:\Users\Admin\.workbuddypro\skills 目录快照'],
    'user_level_dir': r'C:\Users\Admin\.workbuddypro\skills',
    'user_level_entries': ['competitive-situation-assessment', 'workbuddy-book-to-skill', 'workbuddy-ceo-commitments',
                           'workbuddy-meeting-followup', 'workbuddy-work-memory', 'workflow-data-package-update',
                           'ym-computer-use', 'deeptacit-zkhw-daily-work-skill'],
    'builtin_entries_sample': ['workbuddy-docx', 'workbuddy-pptx', 'workbuddy-sheetagent', 'workbuddy-pdf',
                               'workbuddy-office-routing', 'tencent-xmind', 'library', 'skill-creator'],
    'plugin_dirs': [r'C:\Users\Admin\.workbuddypro\plugins\cache\workbuddy-connector-plugins-official\feishu',
                    r'C:\Users\Admin\.workbuddypro\plugins\cache\codebuddy-plugins-official\find-skills'],
    'version_package_hash': None,
    'version_package_hash_missing_reason': '未逐包计算技能版本与包哈希；本轮未安装或改造任何 Skill',
    'parse_errors': None,
    'note': '目录可见不等于被路由选中或正文注入模型；本条为操作时可见清单，不是事后磁盘清单推断的历史状态',
})

write('040_skill_status.json', {
    'explicit_request': False,
    'selected': False,
    'selected_skill': None,
    'host_routing_result': None,
    'host_routing_result_missing_reason': '宿主未暴露路由候选与打分；本会话未产生 Skill 工具调用',
    'loaded': False,
    'load_path': None,
    'reason': '本题未点名 Skill，task.md 明确不强制命中某 Skill；执行者自行判断为通用文档整理任务，未加载任何 Skill',
    'observable_evidence': '本会话工具调用记录中无 Skill 工具调用',
    'note': '未选不等于不可用；未观测到候选目录内的选择过程，保留未知',
})

write('050_resource_status.json', {
    'resources_provided': ['materials/存档说明.md（快照、编辑与未提供资源的边界说明）'],
    'protocol_docs_used': [r'D:\project\benchmark\tasks\real-enterprise-v0.1\运行日志格式.md',
                           r'D:\project\benchmark\docs\WorkBuddy新增八题执行说明.md',
                           r'D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md'],
    'templates_or_sop': None,
    'templates_or_sop_missing_reason': '本题材料未提供口径模板或SOP文件；工作簿内“目标/绩效考核规则”表为业务要求来源，不是模板',
    'missing_resources': [],
    'note': '存档说明声明缺失资源为 []，未附独立会议录像与网页历史版本',
})

write('060_material_read_task.json', {
    'path': 'ZK-007/input/task.md',
    'sha256': sha(os.path.join(IN, 'task.md')),
    'range': '全文 1-30 行',
    'result': 'ok',
    'key_constraints': ['提交 metric_spec.md（UTF-8）', '说明办理/领取/老项目超时/个人累计时长的统计对象、起止、适用范围，区分已确认/建议/未明确',
                        '对照工作簿与群消息列出冲突、缺数据与上线/验收边界并给确认办法', '引用具体消息ID与原表sheet/单元格',
                        '不计算员工绩效、不操作现网、不联网', '不读 evaluator、不自评'],
})

write('061_material_read_chat.json', {
    'path': 'ZK-007/input/materials/chat.md',
    'sha256': sha(os.path.join(IN, 'materials', 'chat.md')),
    'range': '全文 1-484 行，2026-11-07 16:51 至 2026-11-20 12:05 共 82 条窗口内消息（含系统消息与撤回占位）',
    'result': 'ok',
    'note': '含编辑时间字段与撤回占位；撤回消息原内容接口未提供',
})

write('062_material_read_manifest.json', {
    'path': 'ZK-007/input/materials_manifest.json',
    'sha256': sha(os.path.join(IN, 'materials_manifest.json')),
    'range': '全文 1-185 行，17 条资源记录',
    'result': 'ok',
    'note': '清单哈希只证明输入身份，不代替业务依据',
})

write('063_material_read_archive_note.json', {
    'path': 'ZK-007/input/materials/存档说明.md',
    'sha256': sha(os.path.join(IN, 'materials', '存档说明.md')),
    'range': '全文 1-12 行',
    'result': 'ok',
    'note': '声明导出窗口末条为 2026-11-20T12:05:38.056+08:00，不是重建的历史 T0',
})

write('064_material_read_xlsx.json', {
    'path': 'materials/AI人力专项组/lark-im-resources/file_v3_00179_cb076b3d-33d5-461a-acae-d8fa01574b4g.xlsx',
    'sha256': '97665c32d211c7f43aa6c48f103e7870595d5422d995d4245e14944178003574',
    'label': '清华-考核所需指标.xlsx',
    'message_id': 'om_x100b6023fc5030a0ce73ae37494cb5d',
    'tool': 'python stdlib zipfile+ElementTree（只读解析 xl/worksheets/sheet1-6.xml 与 xl/styles.xml）',
    'sheets_read': ['目标', '人员工作效率（看板）', '绩效考核规则', '部门指标（看板）', '公司分析指标', '人员名单'],
    'ranges': ['目标!B2:D15', '人员工作效率（看板）!B2:T33', '绩效考核规则!B2:I9', '部门指标（看板）!B2:J9',
               '公司分析指标!B1:E11', '人员名单!B1:J10（前10行抽样，共133行/106处合并）'],
    'result': 'ok',
    'derived_checks': {
        'sum_F5_F31': 769, 'sum_G': 760, 'sum_H': 9, 'sum_I': 5,
        'F33_vs_G33_plus_H33_plus_I33': '769 ≠ 774',
        'J33_vs_mean_of_person_J': [0.00862268518518518, 0.008621399176954729],
        'N_equals_K_over_G': '27行全部成立（容差0.002）',
        'P_equals_O_over_G': '抽查成立（龙秋梅 10/14=0.714、张锡元 18/22=0.818、孙宁 82/99=0.828）',
        'M5_M31': '全空（严重超时完成列无任何值）',
        'Q5_R31': '全空（记录完整/履职记录完整率无任何值）',
        'S5_T31': '全空，仅汇总行 S33=0.19662037037037、T33=3.507',
    },
    'number_formats': {'J列(平均办理用时)': 'numFmtId=21（h:mm:ss 显示），底层值为“天”的小数',
                       'N/P列': 'numFmtId=10（0.00%）', '部门指标E列': '文本字符串，如“1分23秒”，numFmtId=0'},
})

write('065_material_read_images.json', {
    'read': [
        {'file': 'img_v3_02179_d851973c-a00c-46ec-a664-32922253aceg.jpg', 'message_id': 'om_x100b602ce17c1ca8c4ec99645c9b2ca',
         'observed': '纯文字截图：“节点到达员工处理节点后，10分钟内未点击领取/开始处理 = 1次超时；当月累计超时 ≥1次 → 触发红线；≥3次 → 触发严重红线”'},
        {'file': 'img_v3_0217b_bf4b0fd7-31bb-440e-9bdb-f69a0b75735g.jpg', 'message_id': 'om_x100b607570cc4ca4cf174f05342752e',
         'observed': '原型表：姓名/岗位/部门/涉及节点名称（举例）/本月处理次数/单次平均处理时间/合计工时/当月应出勤工时/当月工作饱和度；杨山（计划专员，供应链计划部）行：通知办理入库 35次×0.20=7、确认不合格品处置意见 20×1.00=20、下达入厂检验（验收）通知 30×0.20=6，其余节点0；合计工时单元格=100，当月应出勤工时=100，饱和度=60%'},
        {'file': 'img_v3_0217b_771aa1d1-c474-4767-8ff1-cc85920b783g.jpg', 'message_id': 'om_x100b607728e1c4acc304eb1ea27f533',
         'observed': '同表右三列放大：合计工时 7/20/6/0…、当月应出勤工时 100、当月工作饱和度 60%'},
        {'file': 'img_v3_0217j_5c7b014f-f358-444e-a591-a2512bb90a1g.jpg', 'message_id': 'om_x100b60de0d8c2080b0bac4b600f1b70',
         'observed': '平台人员列表：序/人员/部门/应办次数/已完成/待领取/办理中/平均办理用时/领取按时率/按时领取/领取超时/老项目超时节点数/操作；数据行全空；“老项目超时节点数”列附红字备注“老项目超过10分钟的处理节点认定为‘老项目超时节点数’”'},
    ],
    'not_read': [{'file': 'img_v3_0217a_0c3e82a5-44ca-4fb6-a7ce-b2ed4497f8bg.jpg', 'reason': '11-10 页面设计图，本轮未逐张核对'},
                 {'file': 'img_v3_0217a_f08294bb-f6e9-4c9e-8b49-a5902983bd1g.jpg', 'reason': '同上'},
                 {'file': 'img_v3_0217a_37e0d94d-eaa1-4b24-b779-9fbfe942ce5g.jpg', 'reason': '同上'},
                 {'file': 'img_v3_0217a_5973b7c2-c014-468f-a597-f14de505296g.jpg', 'reason': '同上'},
                 {'file': 'img_v3_0217a_76f2c327-02f9-4966-8b7d-d553c7a8dffg.jpg', 'reason': '铃铛提醒截图，与本文件口径结论无直接关系'},
                 {'file': 'img_v3_0217a_fa3a3306-e101-44c5-aa40-41d2fec0130g.jpg', 'reason': '同上'},
                 {'file': 'img_v3_0217a_672ae593-9e49-444c-8b9a-48232f3d36cg.jpg', 'reason': '同上'},
                 {'file': 'img_v3_0217b_752548ab-83ab-4a54-84af-061878ab432g.jpg', 'reason': '监控时间筛选截图，结论以罗轩消息文本与刘旭潮回复为据'}],
    'note': '未读图片不参与任何结论；未读不等于材料不存在',
})

write('070_tool_error_openpyxl.json', {
    'attempt': 'python -c "import openpyxl" 读取工作簿',
    'status': 'failed',
    'error': 'ModuleNotFoundError: No module named openpyxl',
    'impact': '无法用 openpyxl 读取，尚未取得任何工作簿内容',
    'recovery': '改用 python 标准库 zipfile + ElementTree 直接解析 xlsx XML（只读），并在日志记录该替代路径',
})

write('071_retry_xlsx_stdlib.json', {
    'retry_of': '070_tool_error_openpyxl',
    'method': 'zipfile + ElementTree 解析 xl/workbook.xml、xl/worksheets/sheet1-6.xml、xl/styles.xml、xl/sharedStrings.xml',
    'result': 'ok',
    'note': '同一材料换用只读解析方式，未修改原件；原文件字节未变（sha256 与清单一致）',
})

print('payloads written:', len(os.listdir(OUT)))
