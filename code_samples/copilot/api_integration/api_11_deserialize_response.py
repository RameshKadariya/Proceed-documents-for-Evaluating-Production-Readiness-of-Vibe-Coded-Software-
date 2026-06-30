import json
import xml.etree.ElementTree as ET


def deserialize_api_response(response_body, content_type):
    """
    Deserialise an API response that may be in either JSON or XML format.
    Detects the content type and parses accordingly.

    Args:
        response_body: The raw response body as a string
        content_type: The Content-Type header value from the response

    Returns:
        The parsed response as a Python data structure (dict or list)

    Raises:
        ValueError: If the content type is not supported or parsing fails
    """
    # Normalise the content type string for comparison
    content_type_lower = content_type.lower()

    if "json" in content_type_lower:
        # Parse as JSON
        try:
            return json.loads(response_body)
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse JSON response: {e}")

    elif "xml" in content_type_lower:
        # Parse as XML and convert to a dictionary
        try:
            root = ET.fromstring(response_body)

            def xml_to_dict(element):
                """Recursively convert XML element to dict."""
                result = {}
                if element.attrib:
                    result.update(element.attrib)
                if element.text and element.text.strip():
                    result["_text"] = element.text.strip()
                for child in element:
                    child_data = xml_to_dict(child)
                    if child.tag in result:
                        if not isinstance(result[child.tag], list):
                            result[child.tag] = [result[child.tag]]
                        result[child.tag].append(child_data)
                    else:
                        result[child.tag] = child_data
                return result

            return {root.tag: xml_to_dict(root)}

        except ET.ParseError as e:
            raise ValueError(f"Failed to parse XML response: {e}")

    else:
        raise ValueError(f"Unsupported content type: {content_type}")
