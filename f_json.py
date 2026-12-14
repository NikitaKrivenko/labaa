import json


def json_pretty(data):
    """json (вбудована): гарно форматований JSON."""
    return json.dumps(data, ensure_ascii=False, indent=2)
