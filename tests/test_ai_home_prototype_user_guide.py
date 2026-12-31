import unittest
from pathlib import Path


DOC = Path(__file__).parents[1] / "docs/AI_HOME_PROTOTYPE1_QUICK_START_DRAFT.md"


class PrototypeUserGuideDraftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content = DOC.read_text(encoding="utf-8")

    def test_document_is_explicitly_preprototype_and_not_released(self):
        self.assertIn("PRE-PROTOTYPE DRAFT", self.content)
        self.assertIn("NOT FOR OPERATION", self.content)
        self.assertIn("NOT FOR SALE", self.content)

    def test_not_a_certified_alarm_or_replacement(self):
        self.assertIn("not a certified fire", self.content.lower())
        self.assertIn("must never replace certified alarms", self.content)

    def test_floor_area_rule_is_present_with_ceiling(self):
        self.assertIn("one robot per 150 m²", self.content)
        self.assertIn("rounded up separately for each floor", self.content)

    def test_face_recognition_is_prohibited(self):
        self.assertIn("Face recognition", self.content)
        self.assertIn("prohibited", self.content)

    def test_per_camera_physical_shutter_and_hardware_inhibit_are_required(self):
        self.assertIn("its own opaque, manually operated physical shutter", self.content)
        self.assertIn("independent hardware capture-inhibit", self.content)

    def test_no_power_or_charging_instructions_are_claimed(self):
        self.assertIn("There are no approved user power-on, charging", self.content)
        self.assertIn("Do not connect a battery", self.content)

    def test_release_evidence_gaps_are_listed(self):
        for phrase in ("native CAD", "Non-China COO/ownership", "emergency-stop",
                       "EMC", "support contact", "market compliance"):
            self.assertIn(phrase, self.content)


if __name__ == "__main__":
    unittest.main()
