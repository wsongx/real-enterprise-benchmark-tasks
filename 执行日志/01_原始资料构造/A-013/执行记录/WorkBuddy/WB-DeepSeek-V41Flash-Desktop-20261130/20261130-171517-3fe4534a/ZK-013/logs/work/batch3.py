import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append_events import append

correction = {
    "corrects_seq": 45,
    "superseded_by_seq": 131,
    "what_happened": "第一次 watch 进程（seq 45 MONITOR_START）在 PowerShell 隐藏启动后只完成一次 poll 即随宿主 shell 会话退出而终止：快照 native.session.jsonl 停在 226923 字节（17:19:17），未生成 monitor_summary.json，后续无任何 NATIVE_EVENT/MODEL_USAGE 写入。",
    "evidence_of_failure": {
        "preserved_dir": "ZK-013/logs/native-execution.attempt1_dead",
        "files": ["binding.json (827B, 17:19:17)", "native.session.jsonl (226923B, 17:19:17)"],
        "stdout_log": "ZK-013/logs/monitor.stdout.log 仅含一行启动提示",
        "process_check": "Get-Process -Id 8748 返回不存在",
    },
    "recovery": "按 WorkBuddy 监控说明的采集恢复条款，改用宿主后台任务机制运行同一条 watch 命令；--out 仍为本题目录的 logs/native-execution，binding 参数与首次完全一致（task ZK-013 / phase execution / request_id 01a22bbf588971df9af3a529492fffc4 / dedicated-session）。失败目录改名保留，未删除、未覆盖。",
    "boundary_impact": "无。首次失败发生在 seq 119 TASK_START 之前，也在读取任何 input 之前；TASK_START(seq 119) 与 OUTPUT_SUBMITTED(seq 128) 两个外部标记不受影响，耗时仍按这对标记计算。",
    "not_a_rerun": True,
    "note": "这是采集恢复，不是业务重跑；业务只执行了一次，output 只冻结了一次。",
}

append("CORRECTION", "execution", correction, "CORRECTION_monitor_restart")
