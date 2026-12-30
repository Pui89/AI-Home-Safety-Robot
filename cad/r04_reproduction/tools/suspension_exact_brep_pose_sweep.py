#!/usr/bin/env python3
"""Discrete exact B-rep checks of generated swing-arm, wheel and pivot-bracket STEP geometry.

This is a pose-sampled check, not continuous swept-volume proof or hardware validation.
"""
import json, math, subprocess, sys
from pathlib import Path
import cadquery as cq
ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/"cad/parts"
SUSP=ROOT/"cad/suspension_concept"
REPORT=ROOT/"reports/AI_HOME_SUSPENSION_EXACT_BREP_POSE_SWEEP_QA.json"
(ROOT/"ros2_description/urdf").mkdir(parents=True,exist_ok=True)
subprocess.run([sys.executable,str(ROOT/"build_ai_home_r04.py")],cwd=ROOT,check=True)
subprocess.run([sys.executable,str(ROOT/"suspension_sweep.py")],cwd=ROOT,check=True)
fixed_names=["01_structural_chassis.step","02_lower_tray.step","03_battery_envelope_REFERENCE.step","04_compute_envelope_REFERENCE.step","05_body_shell.step","06_top_cover.step","07_front_sensor_pod_REFERENCE.step","08_estop_reference.step"]+[f"{i:02d}_motor_{i-12:02d}_REFERENCE.step" for i in range(13,17)]+[f"{i:02d}_bumper_rail.step" for i in range(17,21)]
missing=[n for n in fixed_names if not (PARTS/n).exists()]
if missing: raise RuntimeError(f"Missing static R04 STEP parts: {missing}")
fixed={n:cq.importers.importStep(str(PARTS/n)).val() for n in fixed_names}
def measure(moving,target,meta,findings):
    common=moving.intersect(target)
    volume=common.Volume() if not common.isNull() else 0.0
    if volume>1e-5:
        findings.append({**meta,"intersection_volume_mm3":round(volume,6),"status":"COLLISION"})
        return 0.0
    distance=moving.distance(target)
    if distance<3.0:
        findings.append({**meta,"clearance_mm":round(distance,6),"status":"BELOW_3MM"})
    return distance
findings=[]; minimum=float("inf"); checks=0
for sx in (-1,1):
    for sy in (-1,1):
        tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"
        pivot=(sx*105.0,sy*48.0,78.0)
        arm_path=SUSP/f"swing_arm_{tag}.step"
        wheel_path=SUSP/f"wheel_envelope_{tag}.step"
        bracket_path=SUSP/f"pivot_bracket_{tag}.step"
        if not all(p.exists() for p in (arm_path,wheel_path,bracket_path)):
            raise RuntimeError(f"Missing generated suspension STEP for {tag}")
        arm0=cq.importers.importStep(str(arm_path)).val()
        wheel0=cq.importers.importStep(str(wheel_path)).val()
        bracket=cq.importers.importStep(str(bracket_path)).val()
        # Bracket cheeks are static chassis-mounted concept solids.
        for name,target in fixed.items():
            checks+=1
            d=measure(bracket,target,{"corner":tag,"moving":"static_pivot_bracket_STEP","fixed":name},findings)
            minimum=min(minimum,d)
        axis_start=(pivot[0],pivot[1],pivot[2])
        axis_end=(pivot[0]+1.0,pivot[1],pivot[2])
        for deg in range(-12,13):
            arm=arm0.rotate(axis_start,axis_end,float(deg))
            wheel=wheel0.rotate(axis_start,axis_end,float(deg))
            for moving_name,moving in (("generated_swing_arm_STEP",arm),("generated_wheel_STEP",wheel)):
                for name,target in fixed.items():
                    checks+=1
                    d=measure(moving,target,{"corner":tag,"angle_deg":deg,"moving":moving_name,"fixed":name},findings)
                    minimum=min(minimum,d)
status="PASS_DISCRETE_EXACT_BREP_GENERATED_STEP_POSES" if not findings else "FAIL_COLLISION_OR_CLEARANCE"
report={
 "method":"OpenCascade exact B-rep intersection and distance on STEP files exported by suspension_sweep.py, rotated at discrete poses",
 "moving_geometry":"Imported generated swing-arm and wheel STEP solids; pivot-bracket STEP checked in its static installed concept position",
 "static_geometry_source":"Rebuilt R04 reference STEP components from build_ai_home_r04.py",
 "units":"mm","travel_deg":[-12,12],"step_deg":1,"poses_per_corner":25,"corners":4,
 "fixed_components_checked":len(fixed),"exact_brep_component_checks":checks,
 "minimum_measured_clearance_mm":None if minimum==float("inf") else round(minimum,6),
 "required_clearance_mm":3.0,"finding_count":len(findings),"findings":findings,"status":status,
 "excluded_interfaces":["swing-arm to wheel axle interface","swing-arm pivot to bracket bearing/fastener interface","wheel-to-floor contact"],
 "limitations":[
  "Discrete 1-degree poses only; not continuous mathematical swept-volume proof.",
  "Generated concept STEP solids only; no selected hardware, detailed bearings, axle, fasteners, spring/damper, cables, guards or tolerance stack.",
  "Intentional axle and pivot interfaces are excluded from collision checks and require detailed joint design.",
  "Reference envelopes only; no deflection, load, FEA, fatigue, traction, braking, stability or physical test."
 ],
 "decision":"HOLD_PENDING_CONTINUOUS_SWEEP_DETAILED_JOINTS_AND_HARDWARE_INTEGRATION"
}
REPORT.parent.mkdir(parents=True,exist_ok=True)
REPORT.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("exact_brep_component_checks","minimum_measured_clearance_mm","finding_count","status","decision","moving_geometry")},indent=2))
if findings: sys.exit(2)
