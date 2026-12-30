import xml.etree.ElementTree as ET
from pathlib import Path

def test_reference_drawing_is_well_formed_and_explicitly_non_release():
    drawing=Path(__file__).parents[1]/"cad/ai_home_rev_x1_reference/AI_HOME_REV_X1_ENVELOPE_REFERENCE_ONLY.svg"
    root=ET.parse(drawing).getroot()
    assert root.attrib["viewBox"]=="0 0 1400 1180"
    content=" ".join((node.text or "") for node in root.iter() if node.tag.endswith("text"))
    for token in ["270 mm","320 mm","304 mm","NOT A MANUFACTURING DRAWING","HOLD NOT FOR MANUFACTURE"]:
        assert token in content
