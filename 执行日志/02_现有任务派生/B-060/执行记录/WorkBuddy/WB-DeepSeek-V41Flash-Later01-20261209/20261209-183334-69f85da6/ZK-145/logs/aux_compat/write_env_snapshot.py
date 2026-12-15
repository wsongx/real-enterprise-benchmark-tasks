import json
import sys
from pathlib import Path

sys.path.insert(0, r"D:\project\benchmark\tools")
import benchmark_runlog as rl

RUN_ROOT = Path(r"D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6")

data = {
    "record_scope": "执行者在本题会话内实测的环境与模型标识，用于与准备器登记的 conditions 对照；准备器写入的 runner_observed 快照见 seq 2530",
    "observed": {
        "CODEBUDDY_HOST": "workbuddy-desktop",
        "CODEBUDDY_CURRENT_MODEL_ID": "deepseek-v4.1-flash",
        "WORKBUDDY_APP_VERSION": "5.12.0.4016",
        "CODEBUDDY_SESSION_ID": "4448fb4f-cf1f-4762-bc7a-f8421c01d1e7",
        "CODEBUDDY_CONVERSATION_REQUEST_ID": "01a25e890e207f1bb81d15628cb8eb18",
        "native_session_file": r"C:\Users\Admin\.workbuddypro\projects\C-Users-Admin-WorkBuddyPro-2026-12-10-13-59-30\4448fb4f-cf1f-4762-bc7a-f8421c01d1e7.jsonl",
    },
    "registered_conditions_sha256": "f2cebfbe7c46fec8387f72631818975a4b2d9bda028b770d3707608876e58e12",
    "comparison": {
        "effective_model_id": "一致：登记 deepseek-v4.1-flash，实测 deepseek-v4.1-flash",
        "requested_model_id": "一致：登记 Deepseek-V4.1-Flash",
        "host_kind": "一致：登记 workbuddy-desktop，实测 workbuddy-desktop",
        "host_version": "不一致：登记 5.11.0.1755，本题会话实测 WORKBUDDY_APP_VERSION=5.12.0.4016；按用户本次指令保持现有设置与已登记配置执行，未改配置、未改运行根，差异在此据实登记",
        "thinking_strength": "登记为 null（宿主未暴露思考档位）；实测环境变量中同样无思考档位字段",
        "tools_and_permissions": "与登记一致：沙箱开启（CODEBUDDY_SAFE_DELETE_SANDBOX=1、CODEBUDDY_SAFE_DELETE_BULK_GUARD 生效）；权限批准模式仍未经宿主暴露",
    },
    "session_binding": {
        "verified_before_task_read": True,
        "verification": "monitor watch 先于首次读取 task.md 启动；binding.json 写入 session_id/request_id/task_id/phase 与本次实际值一致；进程 PID 39672 在启动后确认存活；随后才 mark start(seq 2832) 并读题",
        "dedicated_session_declared": False,
        "context_isolation_verified": False,
        "note": "本题会话为新建会话，但监控器未声明 dedicated-session，binding.json 中 dedicated_session_declared=false、context_isolation_verified=false；任务归属为调用方绑定，不等于隔离已证明",
    },
    "skill_policy_observed": {
        "loaded": ["workbuddy-office-routing", "workbuddy-pdf", "zkhw-enterprise-data"],
        "installed_or_modified": False,
        "archive_branch": "not_executed",
        "archive_branch_reason": "本题为只读基准执行：题面要求只读本题 input、产物写本题 output、不联系库房或客户；把评测题面与作答正文写入企业协作表属于本轮范围外的外写，未获本题授权。仅执行只读 archive.py status（archive_enabled=true、paused=false、既有 pending 244 行），未执行 capture/sync/flush",
    },
}

item = rl.append(
    RUN_ROOT / "run.log",
    run_id="20261209-183334-69f85da6",
    agent="WorkBuddy",
    config_id="WB-DeepSeek-V41Flash-Later01-20261209",
    phase="setup",
    event="CONFIG_SNAPSHOT",
    task_id="ZK-145",
    data=data,
    record_source="agent_observed",
)
print(json.dumps({"seq": item["seq"], "event": item["event"]}, ensure_ascii=False))
