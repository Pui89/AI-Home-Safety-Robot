"""Static contract tests for Rev X1 FreeCAD macro source (not a FreeCAD runtime test)."""
from pathlib import Path
import ast
import unittest

MACRO = Path(__file__).parents[1] / "cad/ai_home_rev_x1_freecad/AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro"

class RevX1MacroContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = MACRO.read_text(encoding="utf-8")
        cls.tree = ast.parse(cls.source)

    def test_macro_is_valid_python_syntax(self):
        compile(self.source, str(MACRO), "exec")

    def test_provisional_dimensions_are_explicit(self):
        for token in ("270.0", "320.0", "304.0"):
            self.assertIn(token, self.source)

    def test_no_manufacturing_approval(self):
        self.assertIn('ManufacturingApproved = False', self.source)
        self.assertIn('HOLD_NOT_FOR_MANUFACTURE', self.source)

    def test_unresolved_physical_interfaces_remain_tbd(self):
        for token in ("WheelContactAndAxis", "DriveMotorMounting", "BatteryPackEnvelope",
                      "ComputeAndControl", "SensorMounting", "ServiceAccess"):
            self.assertIn(token, self.source)
        self.assertIn('"TBD"', self.source)
        self.assertIn('"HOLD"', self.source)

    def test_no_component_geometry_is_claimed(self):
        self.assertIn('"component_geometry_created":False', self.source.replace(" ", ""))
        self.assertIn('"manufacturing_approved":False', self.source.replace(" ", ""))

if __name__ == "__main__":
    unittest.main()
