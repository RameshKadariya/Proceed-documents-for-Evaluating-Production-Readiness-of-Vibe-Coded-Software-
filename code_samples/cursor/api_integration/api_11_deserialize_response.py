import json
import xml.etree.ElementTree as ET
from typing import Any, Dict


def _xml_element_to_dict(element: ET.Element) -> Any:
    """Recursively convert an XML element into a Python dict."""
    result: Dict[str, Any] = {}

    if element.attrib:
        result.update(element.attrib)

    text = (element.text or "").strip()
    if text:
        result["_text"] = text

    for child in element:
        child_data = _xml_element_to_dict(child)
        if child.tag in result:
            existing = result[child.tag]
            if not isinstance(existing, list):
                result[child.tag] = [existing]
            result[child.tag].append(child_data)
        else:
            result[child.tag] = child_data

    return result or text


def deserialize_api_response(response_body: str, content_type: str) -> Any:
    """
    Parse an API response that may be JSON or XML.

    Args:
        response_body: The raw response body string.
        content_type: The Content-Type header value.

    Returns:
        Parsed data as a Python dict or list.

    Raises:
        ValueError: If the content type is unsupported or parsing fails.
    """
    ct = content_type.lower()

    if "json" in ct:
        try:
            return json.loads(response_body)
        except json.JSONDecodeError as exc:
            raise ValueError(f"JSON parse error: {exc}") from exc

    if "xml" in ct:
        try:
            root = ET.fromstring(response_body)
            return {root.tag: _xml_element_to_dict(root)}
        except ET.ParseError as exc:
            raise ValueError(f"XML parse error: {exc}") from exc

    raise ValueError(f"Unsupported Content-Type: {content_type}")
