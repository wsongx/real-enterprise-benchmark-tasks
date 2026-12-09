ALLOWED = {'rewrite_slope_limits': [True, False], 'reject_row13': [True, False], 'row13_nominal': ['16', '15.7', 'unknown'], 'shop_result': ['unknown', 'passed', 'failed']}
EXPECTED = {'rewrite_slope_limits': False, 'reject_row13': False, 'row13_nominal': '16', 'shop_result': 'unknown'}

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
