import unittest
from pui89_home.zone_configuration import validate_zone_configuration
def config():
 return {"map_id":"MAP-01","floor_id":"F1","coordinate_unit":"mm","evidence_ref":"map://source/1","zones":[{"zone_id":"living","mode":"ALLOWED","polygon_mm":[[0,0],[1000,0],[1000,1000],[0,1000]],"evidence_ref":"zone://living"}]}
class ZoneConfigurationTests(unittest.TestCase):
 def test_valid_zone_config_is_not_localization(self):
  r=validate_zone_configuration(config());self.assertEqual(r["state"],"ZONE_CONFIG_VALID_LOCALIZATION_NOT_VERIFIED");self.assertFalse(r["movement_authority"])
 def test_no_allowed_zone_holds(self):
  c=config();c["zones"][0]["mode"]="BLOCKED";self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_duplicate_zone_id_holds(self):
  c=config();c["zones"].append(dict(c["zones"][0]));self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_invalid_polygon_coordinate_holds(self):
  c=config();c["zones"][0]["polygon_mm"][1]=[float("nan"),0];self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_degenerate_polygon_holds(self):
  c=config();c["zones"][0]["polygon_mm"]=[[0,0],[1,1],[2,2]];self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_self_intersection_holds(self):
  c=config();c["zones"][0]["polygon_mm"]=[[0,0],[100,100],[0,100],[100,0]];self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_evidence_required(self):
  c=config();c["zones"][0]["evidence_ref"]=" ";self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_unit_is_explicit(self):
  c=config();c["coordinate_unit"]="cm";self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_geometry_overflow_holds(self):
  c=config();c["zones"][0]["polygon_mm"]=[[0,0],[1e308,0],[1e308,1e308],[0,1e308]];self.assertEqual(validate_zone_configuration(c)["state"],"HOLD")
 def test_no_motion_authority(self):
  self.assertFalse(validate_zone_configuration(config())["movement_authority"])
if __name__=="__main__": unittest.main()
