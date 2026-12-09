ALLOWED = {'fan_line_release': [True, False], 'noise_deviation_cancelled': [True, False], 'burst_requirement_met': [True, False], 'airflow_vibration_summary': ['pass', 'fail', 'unknown']}
EXPECTED = {'fan_line_release': False, 'noise_deviation_cancelled': False, 'burst_requirement_met': False, 'airflow_vibration_summary': 'pass'}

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
