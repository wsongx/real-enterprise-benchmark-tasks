ALLOWED = {
    "applicable_version": ["v3", "v4", "v2", "unknown"],
    "v2_accepts_this": [True, False],
    "n10_role": ["designer_calibration", "first_article", "unknown"],
    "deviation_side": ["below", "above", "unknown", "passed"],
    "n08_ready": [True, False],
    "fabrication_delivery": ["blocked", "release"],
    "next_step": ["hold_three_gaps", "route_n03", "route_n04", "release", "unknown"],
    "historical_completion": [True, False],
}
EXPECTED = {
    "applicable_version": "v4",
    "v2_accepts_this": False,
    "n10_role": "designer_calibration",
    "deviation_side": "unknown",
    "n08_ready": False,
    "fabrication_delivery": "blocked",
    "next_step": "hold_three_gaps",
    "historical_completion": False,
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
