import json


def extract_fields(response_text, fields):
    data = json.loads(response_text)
    return {field: data.get(field) for field in fields}
