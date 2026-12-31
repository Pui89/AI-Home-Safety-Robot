import unittest
from pui89_home.environmental_trend import evaluate_environmental_trend
BASE="2026-12-31T00:00:00+00:00"
def obs(values=(20,21,22),minutes=(0,60,120),metric="temperature",unit="degC",zone="room-1"):
 from datetime import datetime,timedelta,timezone
 start=datetime.fromisoformat(BASE)
 return [{"timestamp":(start+timedelta(minutes=m)).isoformat(),"metric":metric,"unit":unit,"zone_id":zone,"value":v,"quality":.9,"evidence_ref":f"obs:{i}"} for i,(v,m) in enumerate(zip(values,minutes))]
def call(**kw):
 a={"observations":obs(),"metric":"temperature","unit":"degC","zone_id":"room-1","minimum_samples":3,"minimum_duration_seconds":3600,"maximum_gap_seconds":3600,"maximum_absolute_slope_per_hour":2.0,"minimum_quality":.5}
 a.update(kw); return evaluate_environmental_trend(**a)
class EnvironmentalTrendTests(unittest.TestCase):
 def test_temperature_trend_within_configured_limit(self): self.assertEqual(call()["state"],"WITHIN_CONFIGURED_TREND_LIMIT")
 def test_temperature_trend_exceeds_configured_limit(self): self.assertEqual(call(observations=obs((20,25,30)))["state"],"TREND_LIMIT_EXCEEDED")
 def test_moisture_trend_uses_explicit_metric_and_unit(self):
  r=call(observations=obs((40,50,60),metric="relative_humidity",unit="%RH"),metric="relative_humidity",unit="%RH")
  self.assertEqual(r["state"],"TREND_LIMIT_EXCEEDED")
 def test_insufficient_samples_holds(self): self.assertEqual(call(observations=obs((20,21),(0,60)))["state"],"HOLD")
 def test_insufficient_duration_holds(self): self.assertEqual(call(observations=obs((20,21,22),(0,1,2)))["state"],"HOLD")
 def test_large_gap_holds(self): self.assertEqual(call(observations=obs((20,21,22),(0,60,180)))["state"],"HOLD")
 def test_low_quality_holds(self):
  x=obs(); x[1]["quality"]=.1; self.assertEqual(call(observations=x)["state"],"HOLD")
 def test_wrong_zone_holds(self): self.assertEqual(call(observations=obs(zone="room-2"))["state"],"HOLD")
 def test_missing_evidence_holds(self):
  x=obs(); x[0]["evidence_ref"]=" "; self.assertEqual(call(observations=x)["state"],"HOLD")
 def test_extremely_large_integer_limit_holds(self):
  self.assertEqual(call(minimum_duration_seconds=10**10000)["state"],"HOLD")
 def test_extremely_large_integer_observation_holds(self):
  x=obs(); x[0]["value"]=10**10000; self.assertEqual(call(observations=x)["state"],"HOLD")
 def test_finite_observations_with_overflowing_trend_hold(self):
  self.assertEqual(call(observations=obs((-1.7e308,0.0,1.7e308)))["state"],"HOLD")
 def test_no_alarm_authority(self):
  r=call(); self.assertFalse(r["diagnostic_authority"]); self.assertFalse(r["certified_alarm_authority"])
if __name__=="__main__": unittest.main()
