import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from pui89_home.mission import MissionCommand, MissionEvent, MissionMode, MissionOrchestrator
from pui89_home.mission_checkpoint import create_checkpoint, restore_checkpoint


class MissionCheckpointTests(unittest.TestCase):
    def make(self):
        return MissionOrchestrator({"floor-1","floor-2"},{"floor-1":("a","b","c"),"floor-2":("x",)})

    def active(self):
        m=self.make()
        m.handle(MissionCommand(MissionEvent.START_PATROL,"floor-1",1.0),safety_healthy=True)
        m.handle(MissionCommand(MissionEvent.WAYPOINT_REACHED,"a",2.0),safety_healthy=True)
        return m

    def test_restore_always_enters_safe_hold(self):
        m=self.active(); payload=create_checkpoint(m,saved_at_s=3)
        target=self.make(); r=restore_checkpoint(target,payload,now_s=3.1)
        self.assertTrue(r.restored); self.assertEqual(target.mode,MissionMode.SAFE_HOLD)
        self.assertFalse(r.actuator_authority); self.assertEqual(target.completed_waypoints,["a"])

    def test_restore_never_auto_resumes(self):
        m=self.active(); target=self.make()
        restore_checkpoint(target,create_checkpoint(m,saved_at_s=3),now_s=3.1)
        r=target.handle(MissionCommand(MissionEvent.RESUME,timestamp_s=4),safety_healthy=True)
        self.assertEqual(r.mode,MissionMode.SAFE_HOLD)

    def test_clear_requires_new_mission(self):
        m=self.active(); target=self.make()
        restore_checkpoint(target,create_checkpoint(m,saved_at_s=3),now_s=3.1)
        r=target.handle(MissionCommand(MissionEvent.CLEAR_SAFETY_FAULT,timestamp_s=4),safety_healthy=True)
        self.assertEqual(r.mode,MissionMode.IDLE); self.assertIsNone(r.active_zone_id)

    def test_corrupted_checkpoint_latches_safe_hold(self):
        target=self.make(); r=restore_checkpoint(target,"{bad",now_s=5)
        self.assertFalse(r.restored); self.assertEqual(target.mode,MissionMode.SAFE_HOLD)

    def test_checksum_detects_tampering(self):
        m=self.active(); payload=create_checkpoint(m,saved_at_s=3).replace('"a"','"z"')
        target=self.make(); r=restore_checkpoint(target,payload,now_s=3.1)
        self.assertEqual(r.reason,"CHECKPOINT_INTEGRITY_FAILURE"); self.assertEqual(target.mode,MissionMode.SAFE_HOLD)

    def test_stale_checkpoint_rejected(self):
        target=self.make(); r=restore_checkpoint(target,create_checkpoint(self.active(),saved_at_s=1),now_s=10,max_age_s=2)
        self.assertEqual(r.reason,"STALE_CHECKPOINT")

    def test_future_checkpoint_rejected(self):
        target=self.make(); r=restore_checkpoint(target,create_checkpoint(self.active(),saved_at_s=10),now_s=1)
        self.assertEqual(r.reason,"FUTURE_CHECKPOINT")

    def test_plan_change_rejected(self):
        payload=create_checkpoint(self.active(),saved_at_s=3)
        target=MissionOrchestrator({"floor-1"},{"floor-1":("different",)})
        r=restore_checkpoint(target,payload,now_s=3.1)
        self.assertEqual(r.reason,"MISSION_PLAN_MISMATCH")

    def test_duplicate_json_keys_rejected(self):
        target=self.make(); r=restore_checkpoint(target,'{"schema_version":1,"schema_version":1}',now_s=1)
        self.assertEqual(r.reason,"INVALID_CHECKPOINT_JSON")

    def test_invalid_time_rejected_and_latched(self):
        target=self.make(); r=restore_checkpoint(target,"{}",now_s=float("nan"))
        self.assertEqual(r.reason,"INVALID_REFERENCE_TIME"); self.assertEqual(target.mode,MissionMode.SAFE_HOLD)

    def test_invalid_progress_rejected(self):
        m=self.active(); payload=create_checkpoint(m,saved_at_s=3)
        # Alter progress then recompute a valid checksum to exercise semantic validation.
        import json,hashlib
        from pui89_home.mission_checkpoint import _canonical
        env=json.loads(payload); env["state"]["completed_waypoints"]=["b"]
        body={k:env[k] for k in ("schema_version","saved_at_s","plan_sha256","state")}
        env["sha256"]=hashlib.sha256(_canonical(body)).hexdigest()
        target=self.make(); r=restore_checkpoint(target,json.dumps(env),now_s=3.1)
        self.assertEqual(r.reason,"MISSION_PROGRESS_MISMATCH")

    def test_boolean_schema_version_rejected(self):
        import json,hashlib
        from pui89_home.mission_checkpoint import _canonical
        payload=create_checkpoint(self.active(),saved_at_s=3)
        env=json.loads(payload); env["schema_version"]=True
        body={k:env[k] for k in ("schema_version","saved_at_s","plan_sha256","state")}
        env["sha256"]=hashlib.sha256(_canonical(body)).hexdigest()
        target=self.make(); r=restore_checkpoint(target,json.dumps(env),now_s=3.1)
        self.assertEqual(r.reason,"INVALID_SCHEMA_VERSION_TYPE")

    def test_invalid_unicode_checkpoint_fails_closed(self):
        target=self.make(); r=restore_checkpoint(target,"\\ud800",now_s=1)
        self.assertEqual(r.reason,"INVALID_CHECKPOINT_ENCODING")
        self.assertEqual(target.mode,MissionMode.SAFE_HOLD)

    def test_checkpoint_rejects_boolean_time(self):
        with self.assertRaises(ValueError):
            create_checkpoint(self.make(),saved_at_s=True)


if __name__=="__main__": unittest.main()
