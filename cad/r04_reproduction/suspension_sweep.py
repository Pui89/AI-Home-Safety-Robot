#!/usr/bin/env python3
"""Generate a concept four-wheel swing-arm suspension and sweep its kinematics.
Requires CadQuery 2.8+. This is not a validated or manufacturing-ready design.
"""
from pathlib import Path
import json, math
import cadquery as cq
from cadquery import Vector

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"cad"/"suspension_concept"
REPORT=ROOT/"reports"/"AI_HOME_SUSPENSION_SWEEP_QA.json"
OUT.mkdir(parents=True,exist_ok=True)
PIVOT_Z=78.0
WHEEL_Z=40.0
ARM_RADIUS=5.0
WHEEL_RADIUS=40.0
WHEEL_WIDTH=25.0
TRAVEL_DEG=12.0
STEP_DEG=1.0

def capsule(a,b,r):
    va,vb=Vector(*a),Vector(*b)
    d=vb.sub(va)
    return cq.Solid.makeCylinder(r,d.Length,va,d.normalized()).fuse(
        cq.Solid.makeSphere(r,va)).fuse(cq.Solid.makeSphere(r,vb))

def arm(sx,sy):
    return capsule((sx*80,sy*48,PIVOT_Z),(sx*120,sy*100,WHEEL_Z),ARM_RADIUS)

def wheel(x,y):
    return cq.Solid.makeCylinder(WHEEL_RADIUS,WHEEL_WIDTH,
        Vector(x-WHEEL_WIDTH/2,y,WHEEL_Z),Vector(1,0,0))

def bracket(sx,sy):
    plates=[]
    for dx in (-7.0,7.0):
        plates.append(cq.Workplane("XY").box(4,22,18)
            .translate((sx*80+dx,sy*48,PIVOT_Z-1)).val())
    return cq.Compound.makeCompound(plates)

assembly=cq.Assembly(name="AI_HOME_R04_SWING_ARM_SUSPENSION_CONCEPT")
for sx in (-1,1):
    for sy in (-1,1):
        tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"
        a,w,b=arm(sx,sy),wheel(sx*120,sy*100),bracket(sx,sy)
        for shape,name in ((a,f"swing_arm_{tag}"),(w,f"wheel_envelope_{tag}"),(b,f"pivot_bracket_{tag}")):
            cq.exporters.export(shape,str(OUT/f"{name}.step"))
            assembly.add(shape,name=name)
assembly.save(str(OUT/"AI_HOME_R04_SUSPENSION_CONCEPT.step"))

def rotate_x(y,z,theta):
    return (y*math.cos(theta)-z*math.sin(theta),
            y*math.sin(theta)+z*math.cos(theta))

angles=[-TRAVEL_DEG+i*STEP_DEG for i in range(int(2*TRAVEL_DEG/STEP_DEG)+1)]
tracks=[]
for sx in (-1,1):
    for sy in (-1,1):
        samples=[]
        for deg in angles:
            y,z=rotate_x(sy*52.0,WHEEL_Z-PIVOT_Z,math.radians(deg))
            c=[round(sx*80.0,3),round(sy*48.0+y,3),round(PIVOT_Z+z,3)]
            samples.append({"angle_deg":deg,"wheel_center_mm":c})
        zs=[s["wheel_center_mm"][2] for s in samples]
        ys=[s["wheel_center_mm"][1] for s in samples]
        tracks.append({"corner":f"{sx}:{sy}","samples":samples,
          "wheel_center_z_range_mm":[min(zs),max(zs)],
          "wheel_center_y_range_mm":[min(ys),max(ys)]})
assert len(tracks)==4 and len(angles)==25
assert all(len(t["samples"])==25 for t in tracks)
assert all(t["wheel_center_z_range_mm"][1]-t["wheel_center_z_range_mm"][0]>20 for t in tracks)

roundtrip=[]
for p in sorted(OUT.glob("*.step")):
    shape=cq.importers.importStep(str(p)).val()
    n=len(shape.Solids())
    if n<1: raise RuntimeError(f"STEP read-back failed: {p.name}")
    roundtrip.append({"file":p.name,"solid_count":n})
master=next(x for x in roundtrip if x["file"]=="AI_HOME_R04_SUSPENSION_CONCEPT.step")
assert master["solid_count"]==16
report={
 "revision":"R04-A suspension concept 0.1","units":"mm",
 "architecture":"Four independent short swing arms; lateral X-axis pivots; spring/damper not dimensioned",
 "wheel_diameter_mm":80,"wheel_width_mm":25,
 "pivot_coordinates_mm":{"x":[-80,80],"y":[-48,48],"z":78},
 "neutral_wheel_centres_mm":{"x":[-120,120],"y":[-100,100],"z":40},
 "arm_capsule_radius_mm":ARM_RADIUS,"travel_deg":[-TRAVEL_DEG,TRAVEL_DEG],
 "sweep_step_deg":STEP_DEG,"samples_per_wheel":len(angles),
 "total_kinematic_samples":len(angles)*4,"step_files_read_back":len(roundtrip),
 "step_roundtrip":roundtrip,"sweep_tracks":tracks,
 "checks":{"four_modules_generated":"PASS","all_four_wheels_swept":"PASS",
 "all_angles_sampled":"PASS","step_export_readback":"PASS",
 "full_cad_interference_audit":"NOT_RUN","spring_damper_sizing":"NOT_DESIGNED",
 "bearing_axle_fastener_design":"NOT_DESIGNED","chassis_mount_load_analysis":"NOT_RUN",
 "fatigue_fea":"NOT_RUN","floor_contact_and_traction":"NOT_TESTED","physical_prototype":"NOT_BUILT"},
 "limitations":["Independent arm rotation only; no coupled chassis pitch/roll or terrain model.",
 "Wheel-centre sweep is relative to a fixed chassis datum; floor contact and chassis lift are not solved.",
 "Spring/damper, bearings, axle, retainers, seals, cables and fasteners are not engineered or selected.",
 "No obstacle, carpet, slippery-floor, durability or safety performance is proven.",
 "STEP files are concept geometry, not a manufacturing package."],
 "decision":"CONCEPT_ONLY_HOLD_FOR_ENGINEERING_REVIEW"}
REPORT.parent.mkdir(parents=True,exist_ok=True)
REPORT.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("revision","total_kinematic_samples","step_files_read_back","checks","decision")},indent=2))
