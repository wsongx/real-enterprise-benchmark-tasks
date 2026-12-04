# -*- coding: utf-8 -*-
"""结构与明确模拟状态字段校验，语义由人工评审。"""
import json
ALLOWED=json.loads('{"feedback": ["conditional", "always_done", "not_applicable"], "vendor_inspection": ["unknown", "confirmed", "waived"], "warehouse_output": ["ledger_and_erp", "photos_only", "none"], "offline_path": ["needs_decision", "automatically_skip", "verified_complete"]}')
EXPECTED=json.loads('{"feedback": "conditional", "vendor_inspection": "unknown", "warehouse_output": "ledger_and_erp", "offline_path": "needs_decision"}')
def check_decision(obj):
 errors=[]
 if not isinstance(obj,dict):return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
 if set(obj)!=set(ALLOWED):errors.append('fields_mismatch')
 for k,opts in ALLOWED.items():
  v=obj.get(k)
  if k not in obj or not any(type(v)==type(x) and v==x for x in opts):errors.append('invalid_'+k)
 result={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
 return {'structural_passed':not errors,'errors':errors,'field_results':result,'all_expected':not errors and all(result.values())}
