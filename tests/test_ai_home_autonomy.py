import unittest
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from pui89_home.autonomy import (
 AnonymousTracker,Detection,Pose2D,OccupancyGrid,AStarPlanner,ConstantVelocityPredictor,
 PatrolWaypoint,PatrolScheduler,DockingController,DockState,DiagnosticInput,SelfDiagnostics,
 PerformanceMonitor,camera_azimuth_coverage,simulate_floor_coverage,AIHomeRuntime
)

class AnonymousTrackingTests(unittest.TestCase):
 def test_track_persists_across_frames_without_identity(self):
  t=AnonymousTracker(); a=t.update([Detection("person",(0.1,0.1,0.3,0.5),0.9,0)],0)
  b=t.update([Detection("person",(0.11,0.1,0.31,0.5),0.9,0.1)],0.1)
  self.assertEqual(a[0]["track_id"],b[0]["track_id"])
  self.assertNotIn("name",b[0]); self.assertNotIn("face",b[0])
 def test_tracks_expire(self):
  t=AnonymousTracker(max_age_s=1); t.update([Detection("person",(0,0,.2,.2),.8,0)],0)
  self.assertEqual(t.update([],2),())
 def test_invalid_detection_rejected(self):
  with self.assertRaises(ValueError): AnonymousTracker().update([Detection("x",(0,0,2,2),.9,0)],0)

class MappingPlanningTests(unittest.TestCase):
 def test_scan_updates_occupancy(self):
  g=OccupancyGrid(4,4,.1); r=g.update_scan(Pose2D(1,1,0),[1.0],0,0,2)
  self.assertGreater(r["occupied_cells"],0)
 def test_bad_pose_rejected(self):
  with self.assertRaises(ValueError): OccupancyGrid().update_scan(Pose2D(float("nan"),0,0),[1],0,0,2)
 def test_astar_finds_route(self):
  g=OccupancyGrid(5,5,.5)
  for y in range(g.h):
   for x in range(g.w): g.mark_free((x,y))
  p=AStarPlanner().plan(g,(.5,.5),(4,4))
  self.assertIsNotNone(p); self.assertEqual(p[0],(.5,.5)); self.assertAlmostEqual(p[-1][0],4)
 def test_astar_rejects_occupied_goal(self):
  g=OccupancyGrid(2,2,.1)
  for y in range(g.h):
   for x in range(g.w): g.mark_free((x,y))
  c=g._cell(.5,.5); g.cells[c[1]][c[0]]=2
  self.assertIsNone(AStarPlanner().plan(g,(.1,.1),(.5,.5)))
 def test_unknown_space_is_not_planned_by_default(self):
  self.assertIsNone(AStarPlanner().plan(OccupancyGrid(),(.1,.1),(1,1)))
 def test_diagonal_corner_cutting_is_blocked(self):
  g=OccupancyGrid(2,2,1)
  for y in range(g.h):
   for x in range(g.w): g.mark_free((x,y))
  g.cells[0][1]=2; g.cells[1][0]=2
  self.assertIsNone(AStarPlanner().plan(g,(0,0),(1,1)))

class PredictionPatrolTests(unittest.TestCase):
 def test_velocity_prediction(self):
  p=ConstantVelocityPredictor(); p.update(1,0,0,0); r=p.update(1,1,0,1,2)
  self.assertGreater(r["predicted_xy_m"][0],1)
 def test_prediction_caps_speed(self):
  p=ConstantVelocityPredictor(max_speed_mps=2); r=p.update(1,0,0,0); r=p.update(1,10,0,1)
  self.assertLessEqual(r["velocity_mps"][0],2)
 def test_patrol_prioritizes_unvisited(self):
  s=PatrolScheduler([PatrolWaypoint("a",0,0),PatrolWaypoint("b",1,1)])
  self.assertEqual(s.next_waypoint(0).waypoint_id,"a")
  s.mark_visited("a",0); self.assertEqual(s.next_waypoint(1).waypoint_id,"b")
 def test_patrol_revisits_oldest_waypoint(self):
  s=PatrolScheduler([PatrolWaypoint("a",0,0),PatrolWaypoint("b",1,1)])
  s.mark_visited("a",0); s.mark_visited("b",10)
  self.assertEqual(s.next_waypoint(20).waypoint_id,"a")

class DockDiagnosticsTests(unittest.TestCase):
 def test_docking_happy_path_is_proposal_only(self):
  d=DockingController(); self.assertEqual(d.step(request=True,beacon_seen=False,alignment_error_m=None,contact=False,charge_current_a=None)["state"],"SEARCH")
  d.step(request=True,beacon_seen=True,alignment_error_m=None,contact=False,charge_current_a=None)
  d.step(request=True,beacon_seen=True,alignment_error_m=.01,contact=False,charge_current_a=None)
  d.step(request=True,beacon_seen=True,alignment_error_m=.01,contact=True,charge_current_a=None)
  r=d.step(request=True,beacon_seen=True,alignment_error_m=.01,contact=True,charge_current_a=.5)
  self.assertEqual(r["state"],DockState.CHARGING.value); self.assertFalse(r["actuator_authority"])
 def test_bad_alignment_faults(self):
  d=DockingController(); d.step(request=True,beacon_seen=False,alignment_error_m=None,contact=False,charge_current_a=None)
  d.step(request=True,beacon_seen=True,alignment_error_m=None,contact=False,charge_current_a=None)
  self.assertEqual(d.step(request=True,beacon_seen=True,alignment_error_m=float("nan"),contact=False,charge_current_a=None)["state"],"FAULT")
 def test_sensor_failure_safe_hold(self):
  r=SelfDiagnostics().evaluate(DiagnosticInput({"camera":False},24,40))
  self.assertEqual(r["status"],"DEGRADED_SAFE_HOLD")
 def test_thermal_limit_safe_hold(self):
  r=SelfDiagnostics().evaluate(DiagnosticInput({"camera":True},24,90))
  self.assertIn("COMPUTE_THERMAL",r["faults"])
 def test_malformed_battery_telemetry_fails_closed(self):
  r=SelfDiagnostics().evaluate(DiagnosticInput({"camera":True},"24",40))
  self.assertIn("BATTERY_TELEMETRY",r["faults"])
 def test_malformed_docking_alignment_faults(self):
  d=DockingController(); d.step(request=True,beacon_seen=True,alignment_error_m=None,contact=False,charge_current_a=None)
  r=d.step(request=True,beacon_seen=True,alignment_error_m="aligned",contact=False,charge_current_a=None)
  self.assertEqual(r["state"],"FAULT")

class MonitoringCoverageTests(unittest.TestCase):
 def test_performance_window(self):
  p=PerformanceMonitor(window=2); p.record("fps",10,0); p.record("fps",20,1); p.record("fps",30,2)
  self.assertEqual(p.summary()["fps"]["count"],2); self.assertEqual(p.summary()["fps"]["mean"],25)
 def test_four_quadrants_leave_no_ideal_azimuth_gap_if_fov_90(self):
  r=camera_azimuth_coverage([(0,90),(90,90),(180,90),(270,90)])
  self.assertAlmostEqual(r["coverage_fraction"],1.0)
 def test_four_quadrants_60deg_leave_gaps(self):
  r=camera_azimuth_coverage([(0,60),(90,60),(180,60),(270,60)])
  self.assertLess(r["coverage_fraction"],1.0); self.assertTrue(r["blind_gaps_deg"])
 def test_150sqm_idealized_patrol_grid(self):
  r=simulate_floor_coverage(15,10,1)
  self.assertEqual(r["area_m2"],150); self.assertIsNone(r["coverage_fraction"])
  self.assertEqual(r["status"],"SCENARIO_GENERATED_NOT_COVERAGE_VERIFIED")
  self.assertGreater(r["waypoint_count"],100)
 def test_integrated_runtime_degrades_on_sensor_fault(self):
  rt=AIHomeRuntime(OccupancyGrid(),PatrolScheduler([]))
  r=rt.status(DiagnosticInput({"lidar":False},24,45))
  self.assertEqual(r["status"],"SAFE_HOLD"); self.assertFalse(r["actuator_authority"])

if __name__=="__main__":unittest.main()
