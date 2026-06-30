import xml.etree.ElementTree as ET


def parse_xml_file(path):
    tree = ET.parse(path)
    root = tree.getroot()

    def element_to_dict(elem):
        result = {"tag": elem.tag, "text": elem.text, "attrib": elem.attrib, "children": []}
        for child in elem:
            result["children"].append(element_to_dict(child))
        return result

    return element_to_dict(root)
