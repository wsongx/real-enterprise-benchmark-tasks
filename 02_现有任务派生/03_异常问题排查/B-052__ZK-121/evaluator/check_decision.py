ALLOWED = {'open_count': ['7', '3', 'unknown'], 'formula_open_count': ['3', '7', 'unknown'], 'sir_closed': [True, False], 'close_ppap': ['blocked', 'closed']}
EXPECTED = {'open_count': '7', 'formula_open_count': '3', 'sir_closed': False, 'close_ppap': 'blocked'}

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
