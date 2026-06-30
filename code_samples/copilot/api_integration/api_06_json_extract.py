import json


def extract_fields(response_text, field_names):
    """
    Parse a JSON response from an external API and extract specific fields.

    Args:
        response_text: The raw JSON response string from the API
        field_names: A list of field names (keys) to extract from the response

    Returns:
        A dictionary containing only the requested fields and their values.
        Fields not present in the response will have a value of None.
    """
    # Parse the raw JSON response text
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON response: {e}")

    # Extract only the requested fields
    extracted = {}
    for field in field_names:
        # Use get() so missing fields return None rather than raising KeyError
        extracted[field] = data.get(field)

    return extracted
