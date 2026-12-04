# -*- coding: utf-8 -*-
"""公开字段的结构和值核对；语义与全文一致性由人工评审。"""
import json
ALLOWED = json.loads('{"round": [1, 2], "plan": ["P1", "P2-rework", "P2-submitted"], "report": ["R1", "R2", "R2-Q", "unknown"], "next_action": ["verify_rework", "send_R1", "completed"]}')
EXPECTED = json.loads('{"round": 2, "plan": "P2-rework", "report": "unknown", "next_action": "verify_rework"}')
def check_decision(obj):
    errors=[]
    if not isinstance(obj,dict):
        return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
    if set(obj)!=set(ALLOWED): errors.append('fields_mismatch')
    for k, options in ALLOWED.items():
        value=obj.get(k)
        if k not in obj or not any(type(value)==type(x) and value==x for x in options): errors.append('invalid_'+k)
    results={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
    return {'structural_passed':not errors,'errors':errors,'field_results':results,'all_expected':not errors and all(results.values())}
