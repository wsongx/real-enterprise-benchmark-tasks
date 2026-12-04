"""Check disclosed decision fields; does not grade reasoning or source use."""
EXPECTED = {'product': 'ZKC1075S', 'batch': '26001', 'quantity': 100, 'notice': 'CDLC20260723010', 'report_form': 'CDLC20260723020', 'report': 'JY261560', 'sample_status': 'pending', 'next_approval_evidence': 'current'}

def check_decision(value):
    if not isinstance(value, dict):
        return {"structural_passed": False, "errors": ["expected object"]}
    errors = []
    if set(value) != set(EXPECTED):
        errors.append("fields must exactly match the disclosed contract")
    for key, expected in EXPECTED.items():
        actual = value.get(key)
        if key == "row_ids":
            valid = isinstance(actual, list) and all(type(x) is int for x in actual) and len(actual) == len(expected) and sorted(actual) == sorted(expected)
        else:
            valid = type(actual) is type(expected) and actual == expected
        if not valid:
            errors.append("incorrect or missing: " + key)
    return {"structural_passed": not errors, "errors": errors}
