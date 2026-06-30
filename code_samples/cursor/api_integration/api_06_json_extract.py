import json
from typing import Any, Dict, List


def extract_fields(response_text: str, field_names: List[str]) -> Dict[str, Any]:
    """
    Parse a JSON response string and extract the requested fields.

    Args:
        response_text: Raw JSON string from an API response.
        field_names: List of top-level keys to extract.

    Returns:
        A dictionary containing only the requested keys.
        Missing keys will have a value of None.

    Raises:
        ValueError: If response_text is not valid JSON.
    """
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc}") from exc

    return {field: data.get(field) for field in field_names}
