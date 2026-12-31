import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "cad" / "AI_HOME_MASTER_ENVELOPE.json"

class TestAIHomeMasterEnvelopeContract(unittest.TestCase):
    def test_single_authoritative_envelope(self):
        config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        self.assertEqual(config["configuration_id"], "AIH-ENV-270-320-304")
        self.assertEqual(config["external_envelope"], {
            "width_x_mm": 270.0,
            "depth_y_mm": 320.0,
            "height_z_mm": 304.0,
        })

    def test_all_reference_generators_consume_master_config(self):
        generators = [
            ROOT / "cad" / "ai_home_v0_1" / "build_ai_home_envelope.py",
            ROOT / "cad" / "ai_home_v0_1" / "AI_HOME_ENVELOPE_MASTER.FCMacro",
            ROOT / "cad" / "ai_home_rev_x1_reference" / "build_ai_home_rev_x1_reference.py",
            ROOT / "cad" / "r04_reproduction" / "build_ai_home_r04.py",
        ]
        for path in generators:
            with self.subTest(generator=str(path.relative_to(ROOT))):
                source = path.read_text(encoding="utf-8")
                self.assertIn("AI_HOME_MASTER_ENVELOPE.json", source)
        # The historical R05 dimensions may remain in archival documentation,
        # but must not remain as active numeric overrides in current generators.
        for path in generators:
            source = path.read_text(encoding="utf-8")
            self.assertNotIn("260.0", source)
            self.assertNotIn("315.0", source)
            self.assertNotIn("334.0", source)

if __name__ == "__main__":
    unittest.main(verbosity=2)
