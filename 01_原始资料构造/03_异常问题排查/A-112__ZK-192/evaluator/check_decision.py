ALLOWED = {'reel_lines': ['27_52', '27_502', '17_52'], 'action': ['rollback', 'keep_inbound', 'merge_now'], 'root_cause': ['unconfirmed', 'nanning_mixed'], 'batch_rule': ['unknown', 'explained']}
EXPECTED = {'reel_lines': '27_52', 'action': 'rollback', 'root_cause': 'unconfirmed', 'batch_rule': 'unknown'}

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
