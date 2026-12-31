import unittest
from pui89_home.offline_runtime import evaluate_local_first_runtime as assess
def call(**kw):
 a={"local_assets_ready":True,"local_storage_ready":True,"local_clock_valid":True,
    "cloud_dependency_required":False,"remote_feature_requested":False,"network_state":"DISCONNECTED"}
 a.update(kw); return assess(**a)
class OfflineRuntimeTests(unittest.TestCase):
 def test_local_runtime_ready_without_network(self): self.assertEqual(call()["state"],"LOCAL_ONLY_READY")
 def test_connected_network_does_not_become_dependency(self): self.assertEqual(call(network_state="CONNECTED")["state"],"LOCAL_ONLY_READY")
 def test_unknown_network_does_not_enable_cloud_fallback(self):
  r=call(network_state="UNKNOWN"); self.assertEqual(r["state"],"LOCAL_ONLY_READY"); self.assertFalse(r["cloud_fallback_authority"])
 def test_cloud_dependency_blocks_offline_mode(self): self.assertEqual(call(cloud_dependency_required=True)["state"],"OFFLINE_BLOCKED")
 def test_missing_local_assets_holds(self): self.assertEqual(call(local_assets_ready=False)["state"],"HOLD")
 def test_missing_local_storage_holds(self): self.assertEqual(call(local_storage_ready=False)["state"],"HOLD")
 def test_invalid_local_clock_holds(self): self.assertEqual(call(local_clock_valid=False)["state"],"HOLD")
 def test_remote_feature_is_suppressed_not_required(self):
  r=call(remote_feature_requested=True); self.assertEqual(r["state"],"LOCAL_ONLY_READY"); self.assertFalse(r["remote_feature_available"])
 def test_unknown_input_holds(self): self.assertEqual(call(network_state="MAYBE")["state"],"HOLD")
if __name__=="__main__": unittest.main()
