import xml.etree.ElementTree as ET
from typing import Dict


def parse_xml_file(path: str) -> Dict:
    parser = ET.XMLParser()
    tree = ET.parse(path, parser=parser)
    root = tree.getroot()

    def to_dict(elem):
        return {
            "tag": elem.tag,
            "text": (elem.text or "").strip(),
            "attrib": dict(elem.attrib),
            "children": [to_dict(child) for child in elem],
        }

    return to_dict(root)
