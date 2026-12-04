# -*- coding: utf-8 -*-
"""公开字段的结构和值核对；语义与全文一致性由人工评审。"""
import json
ALLOWED = json.loads('{"packaging_conclusion": ["qualified", "unqualified", "unknown"], "packaging_rejected": [0, 1, 2, 3], "delivery_accepted": [0, 7, 8, 10], "delivery_rejected": [0, 1, 2, 3], "delivery_next": ["independent_disposition", "release_all", "unknown"]}')
EXPECTED = json.loads('{"packaging_conclusion": "qualified", "packaging_rejected": 2, "delivery_accepted": 7, "delivery_rejected": 1, "delivery_next": "independent_disposition"}')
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
