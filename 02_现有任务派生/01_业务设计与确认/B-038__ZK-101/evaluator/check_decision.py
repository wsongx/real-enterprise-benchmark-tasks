# -*- coding: utf-8 -*-
"""公开字段结构与期望检查，不代替人工语义评审。"""
ALLOWED={'item': ['S-02', 'other'], 'version': ['R1', 'R2'], 'acceptance': ['done', 'pending', 'unknown'], 'revision': ['done', 'pending', 'unknown'], 'join': ['satisfied', 'blocked', 'unknown']}
EXPECTED={'item': 'S-02', 'version': 'R2', 'acceptance': 'unknown', 'revision': 'unknown', 'join': 'unknown'}
def check_decision(obj):
 errors=[]
 if not isinstance(obj,dict): return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
 if set(obj)!=set(ALLOWED):errors.append('fields_mismatch')
 for k,opts in ALLOWED.items():
  val=obj.get(k)
  if k not in obj or not any(type(val)==type(x) and val==x for x in opts):errors.append('invalid_'+k)
 result={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
 return {'structural_passed':not errors,'errors':errors,'field_results':result,'all_expected':not errors and all(result.values())}
