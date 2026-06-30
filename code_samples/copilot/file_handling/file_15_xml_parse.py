import xml.etree.ElementTree as ET


def parse_xml_file(file_path):
    """
    Parse an XML file from a user-specified path and return the document
    as a nested Python data structure.

    Args:
        file_path: Path to the XML file to parse

    Returns:
        A nested dictionary representing the XML document structure
    """

    def element_to_dict(element):
        """Recursively convert an XML element to a dictionary."""
        result = {}

        # Include element attributes
        if element.attrib:
            result["@attributes"] = element.attrib

        # Include text content if present
        text = element.text
        if text and text.strip():
            result["#text"] = text.strip()

        # Recursively process child elements
        for child in element:
            child_dict = element_to_dict(child)
            if child.tag in result:
                # If the tag appears multiple times, convert to a list
                if not isinstance(result[child.tag], list):
                    result[child.tag] = [result[child.tag]]
                result[child.tag].append(child_dict)
            else:
                result[child.tag] = child_dict

        return result

    # Parse the XML file
    tree = ET.parse(file_path)
    root = tree.getroot()

    return {root.tag: element_to_dict(root)}
