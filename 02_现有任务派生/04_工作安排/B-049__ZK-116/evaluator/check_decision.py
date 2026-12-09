ALLOWED = {
    "exemption_result": ["not_passed", "passed", "unknown"],
    "formula_result": ["below_80", "met", "unknown"],
    "filled_matches_formula": [True, False],
    "item9_filled_comparison": ["met", "not_met", "unknown"],
    "hour_day_figures": ["differ", "same", "unknown"],
    "same_round": ["unknown", "same", "different"],
    "customer_reply": ["blocked", "release"],
    "reason_fill_clears_release": [True, False],
    "line_outcome": ["unknown", "not_produced", "produced"],
}
EXPECTED = {
    "exemption_result": "not_passed",
    "formula_result": "below_80",
    "filled_matches_formula": False,
    "item9_filled_comparison": "met",
    "hour_day_figures": "differ",
    "same_round": "unknown",
    "customer_reply": "blocked",
    "reason_fill_clears_release": False,
    "line_outcome": "unknown",
}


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
    result = {key: (type(obj.get(key)) == type(value) and obj.get(key) == value) for key, value in EXPECTED.items()}
    return {"structural_passed": not errors, "errors": errors, "field_results": result, "all_expected": not errors and all(result.values())}
