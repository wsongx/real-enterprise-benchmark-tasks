ALLOWED = {'inbound_check': ['count_only', 'appearance_and_mark', 'unknown'], 'count_only_applies': [True, False], 'skip_appearance': [True, False], 'changes_normal_return': [True, False]}
EXPECTED = {'inbound_check': 'appearance_and_mark', 'count_only_applies': False, 'skip_appearance': False, 'changes_normal_return': False}

def check_decision(obj):
    errors = []
    if not isinstance(obj, dict):
        return {"structural_passed": False, "errors": ["not_an_object"], "field_results": {}, "all_expected": False}
    if set(obj) != set(ALLOWED):
        errors.append("fields_mismatch")
    for key, options in ALLOWED.items():
        value = obj.get(key)
        if key not in obj or not any(type(value) == type(option) and value == option for option in options):
            errors.append("invalid_" + key)
    result = {key: type(obj.get(key)) == type(value) and obj.get(key) == value for key, value in EXPECTED.items()}
    return {"structural_passed": not errors, "errors": errors, "field_results": result, "all_expected": not errors and all(result.values())}
