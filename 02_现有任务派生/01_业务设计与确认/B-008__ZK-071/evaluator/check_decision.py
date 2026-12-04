# -*- coding: utf-8 -*-
"""公开字段的结构和值核对；语义与全文一致性由人工评审。"""
import json
ALLOWED = json.loads('{"q1_route": ["customer_fa_return", "delivery_nonconforming", "unknown"], "q1_report": ["reviewed_modified", "team_original", "unknown"], "q2_route": ["customer_fa_return", "delivery_nonconforming", "unknown"], "q2_status": ["pending", "completed", "unknown"]}')
EXPECTED = json.loads('{"q1_route": "customer_fa_return", "q1_report": "reviewed_modified", "q2_route": "delivery_nonconforming", "q2_status": "pending"}')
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
