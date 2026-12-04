ALLOWED={'L1': ['ready', 'missing_person', 'missing_content'], 'L2': ['ready', 'missing_person', 'missing_content'], 'optional': ['not_selected', 'selected'], 'dispatch': ['not_evidenced', 'completed'], 'acceptance': ['not_evidenced', 'completed']}
EXPECTED={'L1': 'ready', 'L2': 'missing_content', 'optional': 'not_selected', 'dispatch': 'not_evidenced', 'acceptance': 'not_evidenced'}
def check_decision(obj):
 errors=[]
 if not isinstance(obj,dict): return {'structural_passed':False,'errors':['not_an_object'],'field_results':{},'all_expected':False}
 if set(obj)!=set(ALLOWED):errors.append('fields_mismatch')
 for k,opts in ALLOWED.items():
  val=obj.get(k)
  if k not in obj or not any(type(val)==type(x) and val==x for x in opts):errors.append('invalid_'+k)
 result={k:(type(obj.get(k))==type(v) and obj.get(k)==v) for k,v in EXPECTED.items()}
 return {'structural_passed':not errors,'errors':errors,'field_results':result,'all_expected':not errors and all(result.values())}
