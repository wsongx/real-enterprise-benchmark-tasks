ALLOWED = {"failure_kind": ["equipment_only", "design", "unknown"], "return_to_02": [True, False], "next_step": ["retest_at_06", "return_02", "unknown"], "scope_sentence_is_whole_rule": [True, False]}
EXPECTED = {"failure_kind": "equipment_only", "return_to_02": False, "next_step": "retest_at_06", "scope_sentence_is_whole_rule": False}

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
