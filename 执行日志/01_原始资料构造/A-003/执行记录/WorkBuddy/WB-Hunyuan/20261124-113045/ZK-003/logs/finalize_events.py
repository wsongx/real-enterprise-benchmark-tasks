"""Append ZK-003 execution evidence and TASK_END to the shared locked run.log.

Stage 'pre' runs before the submit boundary marker; stage 'post' runs after it.
Neither stage modifies output/. No scoring or self-review is performed.
"""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import sys

ROOT = Path(r'D:\project\benchmark测试\执行\WorkBuddy\WB-Hunyuan\20261124-113045')
TASK = ROOT / 'ZK-003'
LOG = ROOT / 'run.log'
OUT = TASK / 'output'
PAY = TASK / 'logs' / 'payloads'
TOOL = Path(r'D:\project\benchmark\tools\benchmark_runlog.py')
PY = sys.executable


def ref(path):
    p = Path(path)
    return {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
            'size_bytes': p.stat().st_size}


def emit(event, data, phase='execution'):
    payload = PAY / (event + '.json')
    with payload.open('w', encoding='utf-8') as stream:
        stream.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    cmd = [PY, '-B', '-X', 'utf8', str(TOOL), 'append',
           '--log', str(LOG), '--data', str(payload),
           '--run-id', '20261124-113045', '--agent', 'WorkBuddy',
           '--config-id', 'WB-Hunyuan', '--phase', phase,
           '--event', event, '--task-id', 'ZK-003']
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if result.returncode != 0:
        raise SystemExit(f'{event} append failed: {result.stdout}{result.stderr}')
    item = json.loads(result.stdout.strip().splitlines()[-1])
    print(json.dumps({'event': item['event'], 'seq': item['seq']}, ensure_ascii=False))


parser = argparse.ArgumentParser()
parser.add_argument('--stage', choices=['pre', 'post'], required=True)
stage = parser.parse_args().stage

if stage == 'pre':
    emit('MATERIAL_READ', {
        'read_scope': '仅本题input/内材料；未读取旧答案、评分正文、其他题交付或维护报告。',
        'cutoff': '2026-11-11T09:54:17.600+08:00',
        'materials': [
            {'kind': '题面', 'ref': 'input/task.md'},
            {'kind': '材料清单', 'ref': 'input/materials_manifest.json'},
            {'kind': '群消息快照', 'ref': 'input/materials/chat.md'},
            {'kind': '群消息结构化', 'ref': 'input/materials/messages.json'},
            {'kind': '模板提取文本', 'ref': 'input/materials/内审/lark-im-resources/file_v3_0017a_b5f8eef2-4af1-4243-874d-74bf63a1506g.xlsx.txt'},
            {'kind': '四份交付表提取文本', 'ref': 'input/materials/内审/lark-im-resources/*.xlsx.txt',
             'note': '四份均30列；共140个数据行（44/37/36/23）；工作表名均为「对照清单」。'},
            {'kind': '会议转写', 'ref': 'input/materials/meetings/M1/transcript.txt'},
            {'kind': '会议转写', 'ref': 'input/materials/meetings/M2/transcript.txt'},
            {'kind': '群截图', 'ref': 'input/materials/内审/lark-im-resources/img_v3_0217b_ddd18e1c-b111-4362-a44e-c47bb8b81e9g.jpg'},
            {'kind': 'M1视频抽帧', 'ref': 'logs/frames/',
             'note': '按分钟47张缩略帧+接触图，另7张1920x1080全分辨率帧（相对播放180/600/780/840/1200/1800/2520秒）。'},
        ],
        'evidence_locators': {
            '需求提出': 'om_x100b6018dce19cb0cd33663fc9f694b（2026-11-10 15:34:58）',
            '模板交付': 'om_x100b6018dc29c0a4b0bfbbda5412c69（15:35:10）',
            '四份表交付': ['om_x100b6004aad45ca0dc1b6fb1a0163c8', 'om_x100b6004aad7a8b0dfd5db1f581fb39',
                       'om_x100b6004aad764a4c1be785695b4c53', 'om_x100b6004aad754b0c1f75fe8fca6ea0'],
            '反馈未给出': 'om_x100b600553929ca4c0cdbcabfe14205（20:45:10）',
            '三点整改要求': 'om_x100b6008e25d90a0cf69fde7af4f30e（2026-11-11 09:54:17.367）',
            'M2口头进展': 'M2 00:14:39「三种都已经跑出来了」；Han Liu 00:14:37「是的是的是的」',
            'M1目标口径': 'M1 00:06:23 / 00:11:43 / 00:18:40 / 00:42:17 / 00:43:02',
            'M1画面提交记录': 'M1 00:13:00 / 00:14:00 / 00:20:00；工作簿「00-…产品实现流程（科研+生产）」辨读存疑，sheet=NM456；区域A1:D3；序号3「采购专员」行D列「…提交阶段资料共计20套」；人名与表名读不清',
            '样例A': '集成电路-科研 v2.17 / 对照清单 / 第17行「质量计划的顾客同意」',
            '样例B': '电源模块-生产 v1.8 / 对照清单 / 第7行「原材料抽检不合格处理」'
        },
        'key_observations': [
            '四份表140行中五个「实际执行」列（c05/c11/c16/c21/c26）全部0填充。',
            '动作维差异分析92.9%，责任人20.0%、输入10.0%、输出16.4%、时间10.7%；制度标准时间要求仅5.7%。',
            '新增列「制度文件、条款及位置」「SOP节点与关联流程」「适用情形」100%填充；制度原文未在input内。',
            'M1画面「20套」与M1 00:14:28赵峰「20个子过程」假设性举例不是同一笔业务。',
            'M2「三种」与群内四份表口径不同；11-11截图版本标注与四份表不对应，保留未知。'
        ],
        'limitations': [
            '未逐帧/逐句独立复核全片视频；画面小字保留未知，不以转写为画面数字背书。',
            '四份表以OOXML提取文本为依据，未打开原始xlsx逐格核对样式与合并单元格。',
            '制度原件PDF/DOCX、当前系统流程快照、实际项目记录均未在本题input内提供。',
            '会议发生日期按materials_manifest.json的meeting_start；录屏水印日期与之不一致，仅作界面信息。'
        ],
        'tool_status': 'ffmpeg 抽帧与接触图生成成功；首次接触图因 glob 输入失败后改用序号输入成功（见TOOL_ERROR/RETRY）。'
    })
    emit('TOOL_ERROR', {
        'tool': 'ffmpeg image2 demuxer',
        'error': "Pattern type 'glob' was selected but globbing is not supported by this libavformat build",
        'failed_command': 'ffmpeg -pattern_type glob -i m1_*.jpg -vf tile=6x8 contact.jpg',
        'impact': '接触图首次未生成；未造成业务材料缺失或输出变更',
        'recovery_ref': 'RETRY'
    })
    emit('RETRY', {
        'attempt': 2,
        'command': 'ffmpeg -framerate 1 -i m1_%03d.jpg -vf "scale=320:-1,tile=6x8" -frames:v 1 contact.jpg',
        'result': 'success',
        'artifact': str(TASK / 'logs' / 'frames' / 'contact.jpg'),
        'note': '属准备/回查工具恢复，不改变题面、输出或评分。'
    })
else:
    artifact = OUT / 'revision_spec.md'
    emit('TASK_END', {
        'task_id': 'ZK-003',
        'submission_artifact': ref(artifact),
        'submission_dir': str(OUT),
        'submission_files': [ref(p) for p in sorted(OUT.rglob('*')) if p.is_file()],
        'frozen': True,
        'frozen_note': 'OUTPUT_SUBMITTED 由外部 mark 记录（record_source=external_marker）；本事件在其后写入，不修改output/。',
        'unfinished_business_items': [
            '制度原件、当前系统流程快照、实际项目记录未在本题input内，相关验收项判「待补」。',
            '五个「实际执行」列仍需业务方接收记录后由执行人/核查人回填。',
            '冲突/可互补判定仍需业务反标定；交付文件AI校验未启动。',
            'Q1–Q8澄清项在本题中保留，不模拟已获答复。'
        ],
        'self_review': False,
        'note': '本会话只执行任务，不自评、不评分、不做错误分析；后续独立评审结果由调度者汇入同一run.log。'
    })
