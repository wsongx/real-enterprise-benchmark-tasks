# -*- coding: utf-8 -*-
"""字段和值机器核对；不得替代语义评审。"""
import json
ALLOWED=json.loads('{"pool": ["present", "absent", "unknown"], "step_mapping": ["marketing", "nanning", "unknown"], "assignee": ["unassigned", "assigned", "unknown"], "next": ["verify_mapping", "declare_fixed", "change_hr_only"]}')
EXPECTED=json.loads('{"pool": "present", "step_mapping": "marketing", "assignee": "unassigned", "next": "verify_mapping"}')
def check_decision(obj):
    errors=[]
    if not isinstance(obj,dict): return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
    if set(obj)!=set(ALLOWED): errors.append('fields_mismatch')
    for k,opts in ALLOWED.items():
        val=obj.get(k)
        if k not in obj or not any(type(val)==type(x) and val==x for x in opts): errors.append('invalid_'+k)
    result={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
    return {'structural_passed':not errors,'errors':errors,'field_results':result,'all_expected':not errors and all(result.values())}
