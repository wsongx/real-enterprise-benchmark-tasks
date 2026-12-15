"""Append a batch of run.log events through tools/benchmark_runlog.py append.

Every writer uses the same locked append entry point as the monitor. The data
payload is written to a per-event JSON file and passed via --data as required.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

RUN_ROOT = Path('D:/project/benchmark测试/执行/WorkBuddy/WB-Hy4-ModelSwitch-20261127-r01/20261127-182507')
LOG = RUN_ROOT / 'run.log'
TOOL = Path('D:/project/benchmark/tools/benchmark_runlog.py')
RUN_ID = '20261127-182507'
CONFIG_ID = 'WB-Hy4-ModelSwitch-20261127-r01'
AGENT = 'WorkBuddy'


def append_batch(batch_path: Path) -> None:
    batch = json.loads(batch_path.read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory(prefix='runlog-payload-') as tmp:
        tmpdir = Path(tmp)
        for index, item in enumerate(batch, 1):
            data = item.get('data', {})
            payload = tmpdir / f'payload-{index:03d}.json'
            payload.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
            command = [sys.executable, '-B', '-X', 'utf8', str(TOOL), 'append',
                       '--log', str(LOG), '--data', str(payload),
                       '--run-id', RUN_ID, '--agent', AGENT, '--config-id', CONFIG_ID,
                       '--phase', item['phase'], '--event', item['event']]
            if item.get('task_id'):
                command += ['--task-id', item['task_id']]
            result = subprocess.run(command, capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f'{item["event"]} failed: {result.stderr.strip()}')
            written = json.loads(result.stdout.strip().splitlines()[-1])
            print(json.dumps({'event': written['event'], 'seq': written['seq'],
                              'phase': written['phase'], 'task_id': written['task_id']},
                             ensure_ascii=False))
    print(json.dumps({'batch': str(batch_path), 'events': len(batch), 'log': str(LOG)},
                     ensure_ascii=False))


if __name__ == '__main__':
    for argument in sys.argv[1:]:
        append_batch(Path(argument))
