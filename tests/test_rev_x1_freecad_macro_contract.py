"""Static contract tests for the Rev X1 FreeCAD macro.

These tests validate source-level safeguards only; they do not execute FreeCAD.
"""
from pathlib import Path
import unittest

MACRO = Path(__file__).parents[1] / "cad/ai_home_rev_x1_freecad/AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro"


class RevX1MacroContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = MACRO.read_text(encoding="utf-8")
        cls.compact = "".join(cls.source.split())

    def test_macro_is_valid_python_syntax(self):
        compile(self.source, str(MACRO), "exec")

    def test_provisional_dimensions_are_explicit(self):
        for token in ("270.0", "320.0", "304.0"):
            self.assertIn(token, self.source)

    def test_manufacturing_release_is_explicitly_held(self):
        self.assertIn('HOLD="HOLD_NOT_FOR_MANUFACTURE"', self.compact)
        self.assertIn('root.addProperty("App::PropertyBool","ManufacturingApproved","PUI89")', self.compact)
        self.assertIn("root.ManufacturingApproved=False", self.compact)
        self.assertIn('"manufacturing_approved":False', self.compact)

    def test_reference_envelope_is_not_misrepresented_as_chassis(self):
        self.assertIn("owner target envelope (not chassis)", self.source)
        self.assertIn("REFERENCE ONLY", self.source)
        self.assertIn('"assembly_constraints":"NOT CREATED', self.source)
        self.assertIn('reference.addObject(envelope)', self.source)

    def test_vendor_import_requires_traceability_and_origin_evidence(self):
        for token in (
            '"manufacturer"', '"mpn"', '"country_of_origin"', '"manufacturer_control_country"',
            '"coo_verified"', '"ownership_control_verified"', '"step_sha256"',
            '"datasheet"', '"datasheet_sha256"', '"origin_evidence"', '"release_status"',
            '"transform_mm_deg"', '"APPROVED_FOR_CAD_ASSEMBLY"',
            '"china"', '"prc"', '"cn"',
        ):
            self.assertIn(token, self.source)
        self.assertIn("digest.lower()==str(item[\"step_sha256\"]).lower()", self.compact)
        self.assertIn("len(item[\"origin_evidence\"])>0", self.compact)

    def test_origin_and_datasheet_evidence_are_verified_not_merely_named(self):
        for token in (
            'item["coo_verified"] is True',
            'item["ownership_control_verified"] is True',
            'item["manufacturer_control_country"]',
            'coo not in unresolved_values',
            'control_country not in unresolved_values',
            'evidence_file(evidence,item["id"]+" origin")',
            'evidence_file(datasheet_record,item["id"]+" datasheet")',
            'sha256_file(path).lower()==str(record["sha256"]).lower()',
            'os.path.commonpath',
        ):
            self.assertIn(token, self.source)
        self.assertIn('"datasheet_sha256"', self.source)
        self.assertIn('"ownership_control_verified"', self.source)


    def test_unresolved_interfaces_and_component_geometry_remain_held(self):
        self.assertIn("native_component_geometry_authored = False", self.source)
        self.assertIn('"native_component_geometry_authored":False', self.compact)
        self.assertIn('"vendor_component_geometry_imported":bool(records)', self.compact)
        self.assertIn('"physical_interface_status":PhysicalInterfaceStatus', self.compact)
        for interface in (
            "WheelContactAndAxis", "DriveMotorMounting", "BatteryPackEnvelope",
            "ComputeAndControl", "SensorMounting", "ServiceAccess",
        ):
            self.assertIn(interface, self.source)
        self.assertEqual(self.source.count('"release": "HOLD"'), 6)


if __name__ == "__main__":
    unittest.main()
