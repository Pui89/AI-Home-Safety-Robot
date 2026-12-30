#!/usr/bin/env python3
"""Continuous-angle interval AABB screen using bounds extracted from generated STEP files.

Moving arm and wheel envelopes are enclosed analytically over each continuous
1-degree angular interval. Static component and pivot-bracket bounds are read
from the actual generated STEP solids, not hand-transcribed dimensions.
This remains a conservative broad-phase screen, not exact B-rep swept-volume proof.
"""
import itertools,json,math
from pathlib import Path
import cadquery as cq
ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/"cad/parts"; SUSP=ROOT/"cad/suspension_concept"
PX,PY,PZ=105.0,48.0,78.0
WX,WY,WZ=120.0,100.0,40.0
ARM_R,WHEEL_R,WHEEL_HALF_X,MIN_CLEARANCE=5.0,40.0,12.5,3.0
STATIC_NAMES=["01_structural_chassis.step","02_lower_tray.step","03_battery_envelope_REFERENCE.step","04_compute_envelope_REFERENCE.step","05_body_shell.step","06_top_cover.step","07_front_sensor_pod_REFERENCE.step","08_estop_reference.step"]+[f"{i:02d}_motor_{i-12:02d}_REFERENCE.step" for i in range(13,17)]+[f"{i:02d}_bumper_rail.step" for i in range(17,21)]
def shape_box(shape):
    b=shape.BoundingBox()
    return (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)
missing=[n for n in STATIC_NAMES if not (PARTS/n).exists()]
if missing: raise RuntimeError(f"Missing generated static STEP parts: {missing}; run exact B-rep workflow first")
FIXED={n:shape_box(cq.importers.importStep(str(PARTS/n)).val()) for n in STATIC_NAMES}
def extrema(c,a,b,lo,hi):
    vals=[c+a*math.cos(lo)+b*math.sin(lo),c+a*math.cos(hi)+b*math.sin(hi)]
    root=math.atan2(b,a)
    for k in range(math.floor((lo-root)/math.pi)-1,math.ceil((hi-root)/math.pi)+2):
        t=root+k*math.pi
        if lo<=t<=hi: vals.append(c+a*math.cos(t)+b*math.sin(t))
    return min(vals),max(vals)
def arc_bounds(pivot_y,pivot_z,axle_y,axle_z,lo_deg,hi_deg):
    dy,dz=axle_y-pivot_y,axle_z-pivot_z
    lo,hi=math.radians(lo_deg),math.radians(hi_deg)
    ymin,ymax=extrema(pivot_y,dy,-dz,lo,hi)
    zmin,zmax=extrema(pivot_z,dz,dy,lo,hi)
    return ymin,ymax,zmin,zmax
def gap(a,b):
    ds=(max(0.0,a[0]-b[1],b[0]-a[1]),max(0.0,a[2]-b[3],b[2]-a[3]),max(0.0,a[4]-b[5],b[4]-a[5]))
    return math.sqrt(sum(v*v for v in ds))
findings=[]; lower=[]; interval_count=0
for sx,sy in itertools.product((-1,1),repeat=2):
    py,pz=sy*PY,PZ; ay,az=sy*WY,WZ; x=sx*WX
    for start in range(-12,12):
        end=start+1; interval_count+=1
        ymin,ymax,zmin,zmax=arc_bounds(py,pz,ay,az,start,end)
        arm=(min(sx*PX,x)-ARM_R,max(sx*PX,x)+ARM_R,ymin-ARM_R,ymax+ARM_R,zmin-ARM_R,zmax+ARM_R)
        wheel=(x-WHEEL_HALF_X,x+WHEEL_HALF_X,ymin-WHEEL_R,ymax+WHEEL_R,zmin-WHEEL_R,zmax+WHEEL_R)
        for moving_name,moving_box in (("generated_arm_interval_AABB",arm),("generated_wheel_interval_AABB",wheel)):
            for fixed_name,fixed_box in FIXED.items():
                d=gap(moving_box,fixed_box); lower.append(d)
                if d<MIN_CLEARANCE:
                    findings.append({"corner":f"{sx}:{sy}","angle_interval_deg":[start,end],"moving":moving_name,"fixed":fixed_name,
                                     "aabb_gap_lower_bound_mm":round(d,6),"status":"AABB_OVERLAP_OR_BELOW_3MM"})
bracket_findings=[]; bracket_checks=0
for sx,sy in itertools.product((-1,1),repeat=2):
    tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"
    path=SUSP/f"pivot_bracket_{tag}.step"
    if not path.exists(): raise RuntimeError(f"Missing generated bracket STEP: {path.name}")
    bracket=cq.importers.importStep(str(path)).val()
    solids=bracket.Solids()
    if len(solids)!=2: raise RuntimeError(f"Expected 2 pivot cheek solids in {path.name}; found {len(solids)}")
    for plate_index,plate in enumerate(solids,1):
        bb=shape_box(plate)
        for name,fix in FIXED.items():
            bracket_checks+=1; d=gap(bb,fix)
            if d<MIN_CLEARANCE:
                bracket_findings.append({"corner":tag,"plate_index":plate_index,"fixed":name,"gap_mm":round(d,6)})
report={
 "scope":"Analytic continuous-angle interval AABB lower-bound enclosure for idealized generated arm/wheel geometry; generated STEP bounds for all fixed parts and bracket cheeks",
 "units":"mm","pivot_x_mm":[-PX,PX],"pivot_y_mm":[-PY,PY],"pivot_z_mm":PZ,
 "travel_deg":[-12,12],"interval_width_deg":1,"corners":4,"intervals_per_corner":24,
 "continuous_angle_intervals":interval_count,"fixed_component_envelopes":len(FIXED),
 "static_bounds_source":"Bounding boxes extracted from 16 generated static STEP files by CadQuery",
 "bracket_bounds_source":"Two individual cheek-solid bounding boxes extracted from each generated pivot_bracket STEP",
 "interval_pair_screen_count":interval_count*2*len(FIXED),"bracket_pair_screen_count":bracket_checks,
 "minimum_interval_aabb_gap_lower_bound_mm":round(min(lower),6),
 "required_clearance_mm":MIN_CLEARANCE,"interval_candidates_below_clearance":len(findings),
 "bracket_candidates_below_clearance":len(bracket_findings),
 "interval_findings":findings,"bracket_findings":bracket_findings,
 "limitations":[
  "Analytic interval AABBs conservatively enclose idealized generated capsule-arm and wheel envelopes over every angular interval; this is not exact B-rep swept-volume proof.",
  "Moving arm and wheel interval envelopes use their parametric design dimensions; only static and bracket bounds are extracted directly from STEP.",
  "Excludes tolerances, deflection, detailed joints, bearing/axle/fasteners, spring/damper, cables, guards, tyre deformation and coupled chassis motion.",
  "No load, FEA, fatigue, floor contact, traction, braking, stability or physical tests."
 ],
 "status":"PASS_CONSERVATIVE_CONTINUOUS_INTERVAL_AABB_SCREEN" if not findings and not bracket_findings else "HOLD_REVIEW_INTERVAL_CANDIDATES"
}
(ROOT/"reports").mkdir(exist_ok=True)
(ROOT/"reports/AI_HOME_SUSPENSION_AABB_SWEPT_QA.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("continuous_angle_intervals","interval_pair_screen_count","bracket_pair_screen_count","minimum_interval_aabb_gap_lower_bound_mm","interval_candidates_below_clearance","bracket_candidates_below_clearance","status")},indent=2))
if findings or bracket_findings: raise SystemExit(2)
