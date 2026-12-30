"""Guardrails for the evidence-led AI HOME component screening record."""
from pathlib import Path
import unittest

SCREENING = Path(__file__).parents[1] / "cad/ai_home_v0_3_component_input/COMPONENT_SELECTION_SCREENING.md"
ADDENDUM = Path(__file__).parents[1] / "cad/ai_home_v0_3_component_input/COMPONENT_CANDIDATE_RESEARCH_ADDENDUM.md"


class ComponentSelectionScreeningTests(unittest.TestCase):
    def test_screening_keeps_all_parts_unapproved_and_release_on_hold(self):
        text = SCREENING.read_text(encoding="utf-8")
        self.assertIn("Approved components: **0**.", text)
        self.assertIn("Manufacturing Release: **HOLD**.", text)
        self.assertIn("China-origin/China-controlled", text)

    def test_heavy_integrated_drive_candidate_is_rejected_by_mass_arithmetic(self):
        text = SCREENING.read_text(encoding="utf-8")
        self.assertIn("3.7 kg per unit", text)
        self.assertIn("Two units alone weigh 7.4 kg", text)
        self.assertIn("**Disposition: REJECT against the current ~6 kg robot mass target.**", text)

    def test_research_candidates_are_not_promoted_to_approved_parts(self):
        text = ADDENDUM.read_text(encoding="utf-8")
        self.assertIn("research only; no parts selected or approved", text)
        self.assertIn("HOLD", text)
        self.assertIn("Do not change any component row to NON_CHINA_VERIFIED", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
