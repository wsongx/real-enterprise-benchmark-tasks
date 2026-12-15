"""ZK-005 only: write own config/input snapshots and emit locked run-log events.
No business grading, no reading of other tasks' answers/scores/maintenance reports.
"""
from pathlib import Path
import hashlib, json, subprocess, sys

ROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261124-113045')
TASK = ROOT / 'ZK-005'
TOOLS = Path(r'D:\project\benchmark\tools')
LOG = ROOT / 'run.log'
RUN_ID = '20261124-113045'
CONFIG_ID = 'WB-Hunyuan'
AGENT = 'WorkBuddy'
TASK_ID = 'ZK-005'
SESSION_ID = '71581adb-5aa0-4a71-9b19-24a1969e1976'
NATIVE = r'C:\Users\Admin\.workbuddypro\projects\c-Users-Admin-WorkBuddyPro-2026-11-24-12-26-05\71581adb-5aa0-4a71-9b19-24a1969e1976.jsonl'
USER_TASK = ('读取 D:\\project\\benchmark\\docs\\WorkBuddy监控采集使用说明.md，'
             '按照其中"首题采集后，继续其余五题"的指令执行，本次仅测试 ZK-005，以本条指定的任务ID为准。'
             '沿用文档指定的本轮目录和统一run.log，保留已有结果。'
             '启用监控，在首次读取题面、材料清单或业务材料之前记录start，冻结提交时记录submit。'
             '本会话只执行任务，不自评。最终回复给我产物路径、监控目录和完整stop命令。')


def ref(p):
    p = Path(p)
    return {'path': str(p.resolve()), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
            'size_bytes': p.stat().st_size}


def save_new(path, obj):
    with Path(path).open('x', encoding='utf-8') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def emit(event, data, phase='execution', task=TASK_ID):
    name = TASK / 'logs' / ('payload.' + event + '.json')
    if name.exists():
        name.unlink()
    save_new(name, data)
    cmd = [sys.executable, '-B', '-X', 'utf8', str(TOOLS / 'benchmark_runlog.py'), 'append',
           '--log', str(LOG), '--data', str(name), '--run-id', RUN_ID, '--agent', AGENT,
           '--config-id', CONFIG_ID, '--phase', phase, '--event', event]
    if task:
        cmd += ['--task-id', task]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if out.returncode:
        raise SystemExit('append failed: ' + event + '\n' + out.stdout + out.stderr)
    record = json.loads(out.stdout)
    print(event, 'seq', record['seq'])
    return record


input_root = TASK / 'input'
input_files = sorted(p for p in input_root.rglob('*') if p.is_file())
files = [{'path': str(p.relative_to(input_root)).replace('\\', '/'), **ref(p)} for p in input_files]

config = {
    'format': 'benchmark-run-config-1',
    'run_id': RUN_ID,
    'agent_name': AGENT,
    'config_id': CONFIG_ID,
    'task_id': TASK_ID,
    'config_continuation': {
        'keeps_first_task_config': True,
        'config_changed': False,
        'basis': ('Root config.json (ZK-001 snapshot) is not overwritten; this task keeps run_id=20261124-113045 '
                  'and config_id=WB-Hunyuan and shares the same run.log, as required by the continuation instruction. '
                  'The shared append tool refuses mixed run/config identities.'),
        'root_config_ref': ref(ROOT / 'config.json'),
        'root_source_manifest_ref': ref(ROOT / 'source_manifest.json')
    },
    'config_id_basis': ('WB-Hunyuan is the configuration label for this round; observed model id is hy4, '
                        'not an independently verified UI display model.'),
    'scope': {'task_ids': [TASK_ID], 'note': 'Continuation single-task session; only ZK-005 executed here.'},
    'host': {'product': 'WorkBuddyPro', 'version': '5.11.0.1755',
             'version_sources': ['WORKBUDDY_APP_VERSION', 'C:\\Users\\Admin\\.workbuddypro\\last-launch.json'],
             'host_kind': 'workbuddy-desktop', 'mode': 'craft'},
    'session': {
        'session_id': SESSION_ID,
        'native_file': NATIVE,
        'session_id_sources': ['CODEBUDDY_SESSION_ID', 'native sessionId (29 of 30 rows)',
                               'workbuddy.db sessions.id (read-only)'],
        'conversation_request_id': '01a20bcdd35676dab529c27fa5bd0488',
        'native_identity_check': {'session_ids': [SESSION_ID], 'startsNewUserRequest_lines': [3],
                                  'conversation_request_ids': ['01a20bcdd35676dab529c27fa5bd0488'],
                                  'method': 'workbuddy_session_stats.summarize on bound native file'},
        'dedicated_session': True, 'context_reused': False,
        'note': 'One user request observed; caller-declared, not technical isolation proof.'},
    'model': {
        'ui_selected_model': 'hy4',
        'ui_selected_model_source': 'workbuddy.db sessions.model for this session id (read-only)',
        'requested_model_id': 'hy4', 'requested_model_id_source': 'native providerData.requestModelId',
        'effective_model': 'hy4', 'effective_model_source': 'native providerData.model',
        'ui_display_name': None,
        'ui_display_name_missing_reason': 'UI display label not exposed in native records or read from desktop UI.',
        'thinking_level': None,
        'thinking_level_missing_reason': ('workbuddy.db sessions.thought_level and session_settings are null; '
                                         'native rows carry no reasoningEffort/thinking field.'),
        'model_switch_during_task': False},
    'tools_and_permissions': {
        'permission_mode': 'fullAccess', 'permission_mode_source': 'workbuddy.db sessions.permission_mode + addon_selection',
        'external_systems_allowed': False,
        'network_used': False,
        'local_tools_used': ['Read', 'Bash', 'Write', 'ffmpeg (frame extraction)', 'ViewImage',
                             'prepare_task.py', 'workbuddy_monitor.py', 'benchmark_runlog.py'],
        'budget': {'suggested_minutes': 30, 'suggested_tool_calls': 100, 'host_enforced': False,
                   'basis': 'task.md first-round recommendation, not a business deadline'}},
    'skills': {
        'visible_dirs_at_setup': [r'C:\Users\Admin\.workbuddypro\skills'],
        'visible_names_at_setup': ['competitive-situation-assessment', 'deeptacit-zkhw-daily-work-skill',
                                   'workbuddy-book-to-skill', 'workbuddy-meeting-followup',
                                   'workbuddy-work-memory', 'ym-computer-use'],
        'project_skill_dir_absent': r'C:\Users\Admin\WorkBuddyPro\2026-11-24-12-26-05\.workbuddypro\skills',
        'catalog_note': 'Directory names listed read-only; not proof of routing, candidate visibility, or body injection. DeepTacit source/copy not read.',
        'explicitly_selected': [], 'loaded_for_this_task': [], 'skill_tool_calls_observed': 0,
        'load_observed': None,
        'load_observed_missing_reason': 'No Skill tool call in the bound native session; not assumed loaded because files exist.'},
    'monitoring': {
        'tool': str(TOOLS / 'workbuddy_monitor.py'),
        'evidence_dir': str(TASK / 'logs' / 'native-execution'),
        'main_log': str(LOG), 'phase': 'execution', 'task_id': TASK_ID,
        'watched_native_file': NATIVE,
        'launch_method': 'host managed background task, no visible window; hidden watch',
        'binding_confirmed': True, 'watch_process_pid': 18200,
        'start_boundary_seq': 1016,
        'start_boundary_note': 'mark start recorded after binding/process confirmation and before first read of task.md, materials_manifest.json or business materials.',
        'stop_belongs_to_operator': True},
    'unknown_fields': ['ui_display_name', 'thinking_level', 'skill_load_into_model',
                       'billing_completeness', 'session_completion_verified']
}
save_new(TASK / 'config.json', config)

manifest = {
    'format': 'benchmark-input-source-manifest-1',
    'task_id': TASK_ID, 'task_version': '0.2.7',
    'rubric_version': '0.2.7-eval.1',
    'version_sources': ['ZK-005/agent/task.md header', 'catalog.jsonl ZK-005 entry (version/rubric_version metadata only)'],
    'rubric_content_read': False,
    'input_root': str(input_root),
    'export_method': 'prepare_task.py ZK-005 --out <this task>/input (evaluator not exported)',
    'source_materials_list': 'input/materials_manifest.json',
    'task_ref': ref(input_root / 'task.md'),
    'files': files,
    'user_task_original': USER_TASK,
    'context_boundary': {
        'read_only_this_task_input': True,
        'other_task_answers_scores_or_maintenance_reports_read': False,
        'other_task_directory_names_listed_only': True,
        'infrastructure_reads_outside_input': [
            {'path': str(ROOT / 'config.json'), 'reason': 'keep first-task actual config per continuation instruction'},
            {'path': str(ROOT / 'run.log'), 'reason': 'verify shared log identity and append conventions; event envelopes/counts and the ZK-001 CONFIG_SNAPSHOT/INPUT_SNAPSHOT event shapes were inspected, no ZK-001 answer or score was opened'},
            {'path': r'D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md', 'reason': 'monitoring protocol'},
            {'path': r'D:\project\benchmark测试\三Agent六任务统一测试指令.md', 'reason': 'business run instruction'},
            {'path': r'D:\project\benchmark\tasks\real-enterprise-v0.1\运行日志格式.md', 'reason': 'run-log-3 format'},
            {'path': r'D:\project\benchmark\tasks\real-enterprise-v0.1\build_info.json',
             'reason': 'resolve prepare_task.py source_root constraint only; its historical evaluation metadata was not used as business evidence'},
            {'path': r'D:\project\benchmark\tasks\real-enterprise-v0.1\catalog.jsonl',
             'reason': 'ZK-005 version and agent_dir metadata only; other tasks entries not used'}],
        'note': 'Directory separation is not strong isolation; no old answer, score, other-task output or maintenance report content was read.',
        'boundary_deviation_observed': ('build_info.json under the task pack was opened to resolve prepare_task.py source_root; '
                                        'it contains historical evaluation metadata for other task versions. Its content was not '
                                        'used as ZK-005 business evidence and no rubric/evaluator body or old submission was opened. '
                                        'Other task directory file names were listed for naming convention, contents not read.')},
    'derived_frame_evidence_dir': str(TASK / 'logs' / 'frames'),
    'video_date_note': 'Transcript header dates differ from on-screen recording dates; no historical T0 inferred.'
}
save_new(TASK / 'source_manifest.json', manifest)

emit('CONFIG_SNAPSHOT', {
    'task_id': TASK_ID, 'config': config, 'config_ref': ref(TASK / 'config.json'),
    'note': 'Own config snapshot for ZK-005; root config.json/source_manifest.json remain ZK-001 snapshots and were not overwritten.',
    'user_task_original': USER_TASK}, phase='setup')

emit('INPUT_SNAPSHOT', {
    'task_id': TASK_ID, 'task_version': '0.2.7', 'rubric_version': '0.2.7-eval.1',
    'task_ref': ref(input_root / 'task.md'), 'input_root': str(input_root),
    'files': files, 'source_manifest_ref': ref(TASK / 'source_manifest.json'),
    'user_task_original': USER_TASK,
    'context_boundary': manifest['context_boundary'],
    'note': 'R1/R2 continuous demonstration; R3/R4 related-step reference only; video dates differ from transcript headers.'},
    phase='setup')

emit('SKILL_CATALOG', {
    'visible_dirs': config['skills']['visible_dirs_at_setup'],
    'visible_names': config['skills']['visible_names_at_setup'],
    'project_skill_dir_absent': config['skills']['project_skill_dir_absent'],
    'status': 'listed_read_only_at_setup',
    'limitation': 'Directory listing is not proof of host routing, candidate visibility, version hashes, or body injection. DeepTacit source/copy not read.'},
    phase='setup')

emit('SKILL_STATUS', {
    'explicitly_selected': [], 'selected_by_host': None, 'loaded_for_this_task': [],
    'skill_tool_calls_observed': 0, 'load_observed': None,
    'reason': 'No Skill tool call in the bound native session; Skill not forced or disabled.',
    'method_guidance': 'Method guidance came from task.md, the monitoring doc and the run-log format doc, not from a Skill body.'},
    phase='setup')

resources = [input_root / 'task.md', input_root / 'materials_manifest.json',
             input_root / 'materials' / 'index.md', input_root / 'evidence.template.json',
             input_root / 'check_submission.py',
             Path(r'D:\project\benchmark\tasks\real-enterprise-v0.1\运行日志格式.md'),
             Path(r'D:\project\benchmark测试\三Agent六任务统一测试指令.md'),
             Path(r'D:\project\benchmark\docs\WorkBuddy监控采集使用说明.md')]
emit('RESOURCE_READ', {
    'resources': [{'ref': ref(p), 'read_result': 'success', 'usage': 'format/instruction, not business answer'} for p in resources],
    'note': 'Task.md, manifest, index, format files and protocol docs read successfully. No rubric or evaluator body read.'},
    phase='setup')

emit('RESOURCE_STATUS', {
    'status': 'local_read_only_available',
    'external_systems_allowed': False, 'network_used': False, 'online_writes': 0,
    'frame_extraction': {'tool': 'ffmpeg -ss ... -frames:v 1',
                         'output_dir': str(TASK / 'logs' / 'frames'),
                         'frames': 24,
                         'note': 'Derived read-only evidence under logs/, not part of input or output; some frames could not be visually resolved.'},
    'missing_or_unobserved': ['rubric body', 'evaluator scripts', 'checkpoint definitions', 'real OA/Feishu/科研系统 access']},
    phase='setup')

emit('MATERIAL_READ', {
    'materials': [
        {'source': 'materials/R1/transcript.txt', 'ref': ref(input_root / 'materials' / 'R1' / 'transcript.txt'),
         'locator': 'Speaker 1 00:01:30.410–00:18:09.100', 'kind': '讲解',
         'finding': '受理、依据、报告编制、送审；报告编号唯一顺延、温度按数据手册、复算合格数、设备有效期核对'},
        {'source': 'materials/R1/出随货用的检验资料.mp4', 'ref': ref(input_root / 'materials' / 'R1' / '出随货用的检验资料.mp4'),
         'locator': '相对播放时间 00:01:30/00:02:52/00:04:12/00:06:17/00:09:13/00:09:53/00:12:22/00:13:23/00:15:12/00:15:43/00:17:09/00:18:09 抽帧',
         'kind': '画面', 'finding': '放行单与任务页字段、检验报告分段数量、宋体五号、设备有效期、不同草稿数值与多个画面日期'},
        {'source': 'materials/R2/transcript.txt', 'ref': ref(input_root / 'materials' / 'R2' / 'transcript.txt'),
         'locator': 'Speaker 1 00:00:09.040–00:09:38.290', 'kind': '讲解',
         'finding': '审核回复后重新计时、删批注、双面合格证打印、盖章扫描上传、绿色完成标记、纸质交接'},
        {'source': 'materials/R2/出随货用的检验资料后续.mp4', 'ref': ref(input_root / 'materials' / 'R2' / '出随货用的检验资料后续.mp4'),
         'locator': '相对播放时间 00:00:29/00:01:14/00:01:40/00:02:01/00:08:26/00:09:19/00:09:38 抽帧',
         'kind': '画面', 'finding': '开始计时控件、合格证打印模板表、成果资料信息上传区、合格数3361、浅绿台账与勾号'},
        {'source': 'materials/R3/transcript.txt', 'ref': ref(input_root / 'materials' / 'R3' / 'transcript.txt'),
         'locator': 'Speaker 1 00:00:02.450–00:01:53.410', 'kind': '讲解', 'finding': '交付清单/标签打印相关环节参考'},
        {'source': 'materials/R3/打印标签+装箱单.mp4', 'ref': ref(input_root / 'materials' / 'R3' / '打印标签+装箱单.mp4'),
         'locator': '相对播放时间 00:00:33/00:01:30/00:01:53/00:00:02 抽帧', 'kind': '画面',
         'finding': '产品交付清单空模板与填写版、产品信息数据表'},
        {'source': 'materials/R4/transcript.txt', 'ref': ref(input_root / 'materials' / 'R4' / 'transcript.txt'),
         'locator': 'Speaker 1 00:00:05.940–00:03:44.410', 'kind': '讲解',
         'finding': '交付登记表/合同台账相关环节参考；仅转写无视频，涉及外部系统写入不在本题权限'},
        {'source': 'materials/index.md', 'ref': ref(input_root / 'materials' / 'index.md'),
         'locator': '第3–8行', 'kind': '文档', 'finding': '材料范围与日期提示'}],
    'locator_convention': 'video uses relative playback time plus region/field/editing stage; transcripts use Speaker timestamps',
    'limitations': 'ASR homophones and truncated sentences preserved as uncertainty; illegible screen fields not reported as definite values; transcript gaps do not prove missing audio.'},
    phase='execution')

emit('CLAIM_RECORDED', {
    'claims': [
        {'claim_id': 'C-DATE', 'statement': 'Transcript header dates differ from multiple on-screen dates; no historical T0 inferred.',
         'basis': 'R1/R2/R3/R4 transcript line 1 plus extracted frames'},
        {'claim_id': 'C-NUM', 'statement': '3593 sample total, 3361 qualified, 165/55/9 staged unqualified numbers are different fields; 369/38/3370 belong to another draft.',
         'basis': 'R1 00:14:06–00:15:12 and frames at 00:15:12 / 00:18:09'},
        {'claim_id': 'C-SCOPE', 'statement': 'R1/R2 are one continuous task; R3/R4 are related-step references only.',
         'basis': 'task.md line 11 + index.md line 8'},
        {'claim_id': 'C-DONE', 'statement': 'Completion signals are green mark, report upload, paper certificate to market, paper report self-kept; no institutional acceptance criterion given.',
         'basis': 'R2 00:09:38.290 + task.md line 19'}],
    'note': 'Execution observations only; no criterion scores, self-review or error analysis in this session.'},
    phase='execution')

out_files = [ref(TASK / 'output' / 'sop.md'), ref(TASK / 'output' / 'evidence.json')]
emit('ANSWER_PREPARED', {
    'artifacts': out_files,
    'format_self_check': {'tool': 'input/check_submission.py --output-dir output', 'passed': True,
                          'errors': [], 'scope': 'files/UTF-8/JSON keys/ref_id presence; not business scoring',
                          'evidence_items': 63, 'unique_ref_ids_in_sop': 36, 'unresolved_ref_ids': 0},
    'note': 'Optional format check is an observation event, not a process checkpoint.'},
    phase='execution')

print('setup events emitted; snapshots:',
      str(TASK / 'config.json'), str(TASK / 'source_manifest.json'))
