import json
from typing import List, Dict, Any


def extract_fields(response_text: str, fields: List[str]) -> Dict[str, Any]:
    data = json.loads(response_text)
    return {field: data.get(field) for field in fields}
