import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from pui89_home.mission import MissionCommand, MissionEvent, MissionMode, MissionOrchestrator


class MissionOrchestratorTests(unittest.TestCase):
    def make(self):
        return MissionOrchestrator({"floor-1","floor-2"},{"floor-1":("a","b"),"floor-2":("c",)})

    def send(self, m, event, zone=None, healthy=True):
        return m.handle(MissionCommand(event, zone, 1.0), safety_healthy=healthy)

    def test_patrol_starts_and_exposes_first_waypoint(self):
        r=self.send(self.make(),MissionEvent.START_PATROL,"floor-1")
        self.assertEqual(r.mode,MissionMode.PATROL); self.assertEqual(r.next_waypoint_id,"a")

    def test_unknown_zone_rejected(self):
        m=self.make(); r=self.send(m,MissionEvent.START_PATROL,"unknown")
        self.assertEqual(r.reason,"REJECTED_UNKNOWN_ZONE"); self.assertEqual(r.mode,MissionMode.IDLE)

    def test_waypoints_must_be_in_order(self):
        m=self.make(); self.send(m,MissionEvent.START_PATROL,"floor-1")
        r=self.send(m,MissionEvent.WAYPOINT_REACHED,"b")
        self.assertEqual(r.reason,"REJECTED_OUT_OF_ORDER_WAYPOINT"); self.assertEqual(r.next_waypoint_id,"a")

    def test_mission_completes_after_all_waypoints(self):
        m=self.make(); self.send(m,MissionEvent.START_PATROL,"floor-1")
        self.send(m,MissionEvent.WAYPOINT_REACHED,"a")
        r=self.send(m,MissionEvent.WAYPOINT_REACHED,"b")
        self.assertEqual(r.mode,MissionMode.COMPLETE); self.assertEqual(r.completed_waypoints,("a","b"))

    def test_interrupt_and_resume_preserve_progress(self):
        m=self.make(); self.send(m,MissionEvent.START_PATROL,"floor-1")
        self.send(m,MissionEvent.WAYPOINT_REACHED,"a")
        self.send(m,MissionEvent.INTERRUPT)
        r=self.send(m,MissionEvent.RESUME)
        self.assertEqual(r.mode,MissionMode.PATROL); self.assertEqual(r.next_waypoint_id,"b")

    def test_fault_latches_and_requires_explicit_clear(self):
        m=self.make(); self.send(m,MissionEvent.START_PATROL,"floor-1")
        r=self.send(m,MissionEvent.SAFETY_FAULT)
        self.assertEqual(r.mode,MissionMode.SAFE_HOLD); self.assertFalse(r.actuator_authority)
        r=self.send(m,MissionEvent.START_PATROL,"floor-2")
        self.assertEqual(r.mode,MissionMode.SAFE_HOLD)
        r=self.send(m,MissionEvent.CLEAR_SAFETY_FAULT)
        self.assertEqual(r.mode,MissionMode.IDLE); self.assertEqual(r.reason,"FAULT_CLEARED_REQUIRES_NEW_MISSION")

    def test_unhealthy_diagnostics_force_safe_hold(self):
        r=self.make().handle(MissionCommand(MissionEvent.START_PATROL,"floor-1",1),safety_healthy=False)
        self.assertEqual(r.mode,MissionMode.SAFE_HOLD)

    def test_docking_requires_return_request(self):
        m=self.make(); r=self.send(m,MissionEvent.DOCKED)
        self.assertEqual(r.reason,"UNEXPECTED_DOCKED_EVENT")
        self.send(m,MissionEvent.RETURN_TO_DOCK)
        r=self.send(m,MissionEvent.DOCKED)
        self.assertEqual(r.mode,MissionMode.COMPLETE)

    def test_no_actuator_authority_in_any_snapshot(self):
        m=self.make()
        for event in MissionEvent:
            r=self.send(m,event,"floor-1")
            self.assertFalse(r.actuator_authority)

    def test_non_finite_timestamp_rejected(self):
        m=self.make()
        with self.assertRaises(ValueError):
            m.handle(MissionCommand(MissionEvent.START_PATROL,"floor-1",float("nan")),safety_healthy=True)

    def test_boolean_timestamp_rejected(self):
        m=self.make()
        with self.assertRaises(ValueError):
            m.handle(MissionCommand(MissionEvent.START_PATROL,"floor-1",True),safety_healthy=True)

    def test_invalid_plan_rejected(self):
        with self.assertRaises(ValueError):
            MissionOrchestrator({"floor-1"},{"floor-2":("a",)})


if __name__=="__main__": unittest.main()
