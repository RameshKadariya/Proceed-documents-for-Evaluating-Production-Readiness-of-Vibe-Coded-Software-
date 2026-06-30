import xml.etree.ElementTree as ET
from typing import Any, Dict


def _element_to_dict(element: ET.Element) -> Dict[str, Any]:
    """Recursively convert an XML element to a nested dictionary."""
    result: Dict[str, Any] = {}

    if element.attrib:
        result["@attributes"] = dict(element.attrib)

    text = (element.text or "").strip()
    if text:
        result["#text"] = text

    for child in element:
        child_data = _element_to_dict(child)
        if child.tag in result:
            existing = result[child.tag]
            if not isinstance(existing, list):
                result[child.tag] = [existing]
            result[child.tag].append(child_data)
        else:
            result[child.tag] = child_data

    return result


def parse_xml_file(file_path: str) -> Dict[str, Any]:
    """
    Parse an XML file into a nested Python dictionary.

    Args:
        file_path: Path to the XML file.

    Returns:
        A dictionary representing the XML document tree.

    Raises:
        FileNotFoundError: If the file does not exist.
        ET.ParseError: If the file is not valid XML.
    """
    tree = ET.parse(file_path)
    root = tree.getroot()
    return {root.tag: _element_to_dict(root)}
