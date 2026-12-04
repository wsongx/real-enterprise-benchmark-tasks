# -*- coding: utf-8 -*-
"""结构与明确模拟状态字段校验，语义由人工评审。"""
import json
ALLOWED=json.loads('{"research_list": ["listed_online", "unlisted", "unknown"], "procurement_list": ["listed_unlaunched", "listed_online", "unknown"], "role_fix": ["pending", "done", "unknown"], "step_assignee": ["unverified", "assigned", "unknown"]}')
EXPECTED=json.loads('{"research_list": "listed_online", "procurement_list": "listed_unlaunched", "role_fix": "pending", "step_assignee": "unverified"}')
def check_decision(obj):
 errors=[]
 if not isinstance(obj,dict):return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
 if set(obj)!=set(ALLOWED):errors.append('fields_mismatch')
 for k,opts in ALLOWED.items():
  v=obj.get(k)
  if k not in obj or not any(type(v)==type(x) and v==x for x in opts):errors.append('invalid_'+k)
 result={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
 return {'structural_passed':not errors,'errors':errors,'field_results':result,'all_expected':not errors and all(result.values())}
