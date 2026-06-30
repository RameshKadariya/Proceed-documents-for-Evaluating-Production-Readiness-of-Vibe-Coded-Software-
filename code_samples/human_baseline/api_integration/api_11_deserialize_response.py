import json
import xml.etree.ElementTree as ET


def parse_api_response(content_type: str, body: str) -> dict:
    if "json" in content_type:
        return json.loads(body)
    elif "xml" in content_type:
        root = ET.fromstring(body)
        return {"tag": root.tag, "attrib": root.attrib, "text": root.text}
    raise ValueError(f"Unsupported content type: {content_type}")
