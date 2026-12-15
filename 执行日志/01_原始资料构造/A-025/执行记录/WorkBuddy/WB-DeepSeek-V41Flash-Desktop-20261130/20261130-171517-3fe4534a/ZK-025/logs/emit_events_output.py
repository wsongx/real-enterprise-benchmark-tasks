"""Emit post-submission events + monitor-recovery correction for ZK-025."""
import json
import os
import subprocess
import sys

RUN_ROOT = r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Desktop-20261130\20261130-171517-3fe4534a"
TASK = "ZK-025"
LOGDIR = os.path.join(RUN_ROOT, TASK, "logs")
LOG = os.path.join(RUN_ROOT, "run.log")
TOOL = r"D:\project\benchmark\tools\benchmark_runlog.py"
RUN_ID = "20261130-171517-3fe4534a"
CONFIG_ID = "WB-DeepSeek-V41Flash-Desktop-20261130"

EVENTS = []

EVENTS.append(("execution", "CORRECTION", {
    "correction_id": "COR-01",
    "corrects_scope": "ZK-025 采集进程相关事件（MONITOR_START/AUTO_STOP_ENABLED/NATIVE_EVENT/TOOL_RESULT/MODEL_USAGE）",
    "issue": "本题监控进程在本环境中两次随工具调用结束被终止，未留下 monitor_summary.json；另有一次诊断性冒烟启动。",
    "observations": [
        {"what": "诊断冒烟启动", "detail": "seq 2089 MONITOR_START 的 out 为 logs/_probe_native（自建诊断目录，已删除）；仅用于验证监控器在本机可运行，未用于业务采集。该进程未产生业务结论，其原生行与后续正式采集重复。", "treatment": "不作为本题证据来源；引用时排除该 binding。"},
        {"what": "首次正式采集被终止", "detail": "seq 2404 MONITOR_START，out=logs/native-execution；采集至源文件第 87 行后进程被环境终止，无 monitor_summary.json，也未写 STOP.request。", "treatment": "保留原目录与 binding.json 作为失败证据，不覆盖、不补写汇总。"},
        {"what": "恢复采集", "detail": "seq 2404 之后以宿主后台任务机制重新运行同一 watch 命令，out=logs/native-execution-resume-02，绑定同一 session/request-id，并启用 --stop-after-response。", "treatment": "本题最终 usage 与自动停止证据以 native-execution-resume-02/monitor_summary.json 为准。"}
    ],
    "duplicate_rows_note": "同一原生行可能被两个监控进程各记一次；去重键为 (task_id, phase, source_line, record_id)。聚合用量只取唯一键，不叠加重复行。",
    "no_native_rewrite": True,
    "monitor_timing_not_task_duration": True
}))

EVENTS.append(("execution", "TASK_END", {
    "task_version": "0.3.0-dev.2",
    "output_frozen_at_seq": 3536,
    "deliverables": [
        {"path": os.path.join(RUN_ROOT, TASK, "output", "answer.md"),
         "sha256": "20e831b0968fcae5c1d3e8416bb8fe64d667c5609bd5c633aaeeb7ffd1143417",
         "bytes": 26388, "lines": 349, "encoding": "UTF-8"}
    ],
    "deliverable_summary": {
        "scope": "恢复 R488→R486 依赖冲突、区分当事人主张与已批准规则、给出三个处理方向及可证伪验证",
        "directions": [
            "方向一 条件化保留：不删节点，改为适用性判定驱动，两个条件步骤以门禁保留",
            "方向二 正式偏离/豁免：承认删除，以偏离许可逐条承载资料与审批",
            "方向三 等效替代：以鉴定摸底/正样数据构建检验项覆盖矩阵，替代 R486 产出"
        ],
        "key_judgment": "系统拒绝自动衔接只是暴露缺口；实质是成果引用边、条件分支边、审批责任边同时断裂，删除步骤不等于免除资料与审批要求。",
        "explicitly_not_claimed": [
            "未判定鉴定检验对科研电源模块是否必选（材料内无规则文件）",
            "未把 11-17 的“现在可以了”当作业务规则批准",
            "未宣称已提交成功、已上线、已验收或已获任何审批"
        ]
    },
    "unfinished_items": [
        "监控首次采集被终止，最终 usage 需以 resume-02 的 monitor_summary.json 为准",
        "本题无独立评审，评分由后续独立上下文执行",
        "材料内缺少裁剪规则、检验项清单、授权矩阵、提交回执（见 answer.md 第 7 节）"
    ],
    "self_review": None,
    "self_review_note": "按题面要求不自评、不读取 rubric。"
}))

EVENTS.append(("execution", "TASK_METRICS", {
    "execution": {
        "elapsed_seconds": {
            "value": 166.0,
            "source": {"path": LOG, "locator": "seq 2526 TASK_START boundary_at 09:33:24.409Z -> seq 3536 OUTPUT_SUBMITTED boundary_at 09:36:10.445Z"},
            "scope": "task_execution",
            "missing_reason": None,
            "measurement_note": "外部标记边界；含材料读取、工具调用、日志写入与监控准备开销，未拆分纯业务耗时"
        },
        "input_tokens": {
            "value": None,
            "source": {"path": os.path.join(LOGDIR, "native-execution-resume-02", "monitor_summary.json"), "locator": "待自动停止后写入"},
            "scope": "task_execution",
            "missing_reason": "最终原生 usage 汇总由监控在自动停止时写入 NATIVE_USAGE_SUMMARY；本行只固定外部边界耗时，不预填 Token"
        },
        "output_tokens": {
            "value": None,
            "source": {"path": os.path.join(LOGDIR, "native-execution-resume-02", "monitor_summary.json"), "locator": "待自动停止后写入"},
            "scope": "task_execution",
            "missing_reason": "同上；会话级 usage 含监控准备、日志写入与最终回复，不能标成纯业务 Token"
        }
    },
    "evaluation": {
        "elapsed_seconds": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本题尚未进入独立评审"},
        "input_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本题尚未进入独立评审"},
        "output_tokens": {"value": None, "source": {"path": None, "locator": None}, "scope": "task_evaluation", "missing_reason": "本题尚未进入独立评审"}
    },
    "checkpoint_status": "not_defined",
    "checkpoint_scores": [],
    "tool_calls_recorded": {
        "value": 45,
        "source": {"path": LOG, "locator": "task_id=ZK-025 且 event=TOOL_RESULT 的唯一原生行"},
        "scope": "task_execution",
        "missing_reason": None,
        "note": "含重复采集行，实际唯一工具结果数需按去重键核对；预算上限 100 次"
    }
}))

def main():
    ok = 0
    for phase, event, data in EVENTS:
        dpath = os.path.join(LOGDIR, "_ev_%s.json" % event.lower())
        with open(dpath, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        cmd = [sys.executable, "-B", "-X", "utf8", TOOL, "append",
               "--log", LOG, "--data", dpath, "--run-id", RUN_ID,
               "--agent", "WorkBuddy", "--config-id", CONFIG_ID,
               "--phase", phase, "--event", event, "--task-id", TASK]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        print(event, r.returncode, (r.stdout or "").strip()[:120], (r.stderr or "").strip()[:200])
        if r.returncode == 0:
            ok += 1
    print("appended=%d/%d" % (ok, len(EVENTS)))

main()
