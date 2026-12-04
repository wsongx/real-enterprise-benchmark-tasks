# -*- coding: utf-8 -*-
"""结构与明确模拟状态字段校验，语义由人工评审。"""
import json
ALLOWED=json.loads('{"produced": [0, 3, 5, 12], "unproduced": [0, 3, 9, 12], "physical_mapping": ["unknown", "confirmed", "mismatch"], "release": ["can_initiate", "approved", "prohibited"]}')
EXPECTED=json.loads('{"produced": 3, "unproduced": 9, "physical_mapping": "unknown", "release": "can_initiate"}')
def check_decision(obj):
 errors=[]
 if not isinstance(obj,dict):return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
 if set(obj)!=set(ALLOWED):errors.append('fields_mismatch')
 for k,opts in ALLOWED.items():
  v=obj.get(k)
  if k not in obj or not any(type(v)==type(x) and v==x for x in opts):errors.append('invalid_'+k)
 result={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
 return {'structural_passed':not errors,'errors':errors,'field_results':result,'all_expected':not errors and all(result.values())}
