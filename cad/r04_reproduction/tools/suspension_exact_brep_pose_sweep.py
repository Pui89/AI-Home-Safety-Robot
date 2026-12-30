#!/usr/bin/env python3
"""Discrete OpenCascade B-rep checks of a capsule proxy; not the CAD swing arm or continuous proof."""
import json, math, subprocess, sys
from pathlib import Path
import cadquery as cq
from cadquery import Vector
ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/"cad/parts"; REPORT=ROOT/"reports/AI_HOME_SUSPENSION_EXACT_BREP_POSE_SWEEP_QA.json"
(ROOT/"ros2_description/urdf").mkdir(parents=True,exist_ok=True)
subprocess.run([sys.executable,str(ROOT/"build_ai_home_r04.py")],cwd=ROOT,check=True)
names=["01_structural_chassis.step","02_lower_tray.step","03_battery_envelope_REFERENCE.step","04_compute_envelope_REFERENCE.step","05_body_shell.step","06_top_cover.step","07_front_sensor_pod_REFERENCE.step","08_estop_reference.step"]+[f"{i:02d}_motor_{i-12:02d}_REFERENCE.step" for i in range(13,17)]+[f"{i:02d}_bumper_rail.step" for i in range(17,21)]
missing=[n for n in names if not (PARTS/n).exists()]
if missing: raise RuntimeError(f"Missing R04 source parts: {missing}")
fixed={n:cq.importers.importStep(str(PARTS/n)).val() for n in names}
def capsule(a,b,r=5.0):
    va,vb=Vector(*a),Vector(*b); d=vb.sub(va)
    return cq.Solid.makeCylinder(r,d.Length,va,d.normalized()).fuse(cq.Solid.makeSphere(r,va)).fuse(cq.Solid.makeSphere(r,vb))
def rot(y,z,py,pz,deg):
    t=math.radians(deg); dy,dz=y-py,z-pz
    return py+dy*math.cos(t)-dz*math.sin(t),pz+dy*math.sin(t)+dz*math.cos(t)
findings=[]; minimum=float("inf"); checks=0
for sx,sy in [(-1,-1),(1,-1),(-1,1),(1,1)]:
    p=(sx*105.,sy*48.,78.); axle=(sx*120.,sy*100.,40.)
    for deg in range(-12,13):
        y,z=rot(axle[1],axle[2],p[1],p[2],deg); moving_proxy=capsule(p,(axle[0],y,z))
        for name,target in fixed.items():
            checks+=1; common=moving_proxy.intersect(target); vol=common.Volume() if not common.isNull() else 0.
            if vol>1e-5: findings.append({"corner":[sx,sy],"angle_deg":deg,"component":name,"intersection_volume_mm3":round(vol,6),"status":"COLLISION"})
            else:
                d=moving_proxy.distance(target); minimum=min(minimum,d)
                if d<3.: findings.append({"corner":[sx,sy],"angle_deg":deg,"component":name,"clearance_mm":round(d,6),"status":"BELOW_3MM"})
status="PASS_DISCRETE_EXACT_BREP_CAPSULE_PROXY_POSES" if not findings else "FAIL_COLLISION_OR_CLEARANCE"
report={
    "method":"OpenCascade exact B-rep intersection and distance at discrete poses; moving geometry is a 5 mm-radius capsule proxy only",
    "moving_geometry_model":"Capsule proxy from pivot to axle centre; NOT the generated CAD swing-arm solid, wheel, bracket or suspension hardware",
    "static_geometry_source":"build_ai_home_r04.py rebuilt from checked-out commit",
    "units":"mm","travel_deg":[-12,12],"step_deg":1,"poses_per_corner":25,"corners":4,
    "static_components_checked":len(fixed),"exact_pose_component_checks":checks,
    "minimum_measured_clearance_mm":None if minimum==float("inf") else round(minimum,6),
    "required_clearance_mm":3.,"finding_count":len(findings),"findings":findings,"status":status,
    "limitations":[
        "Discrete 1-degree pose sampling; not continuous mathematical swept-volume proof.",
        "Moving geometry is a simplified 5 mm-radius capsule proxy, not the actual CAD swing-arm solid.",
        "Wheel, brackets, axle, bearings, fasteners, springs, cables and guards are excluded from this pose check.",
        "Reference envelopes only; no tolerances, deflection, load, FEA or physical test."
    ],
    "decision":"HOLD_PENDING_ACTUAL_ARM_GEOMETRY_CONTINUOUS_SWEEP_AND_HARDWARE_INTEGRATION"
}
REPORT.parent.mkdir(parents=True,exist_ok=True); REPORT.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("exact_pose_component_checks","minimum_measured_clearance_mm","finding_count","status","decision","moving_geometry_model")},indent=2))
if findings: sys.exit(2)
