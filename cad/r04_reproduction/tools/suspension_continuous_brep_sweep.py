#!/usr/bin/env python3
"""Exact OpenCascade continuous angular B-rep sweep of generated concept STEP solids.

Revolves each imported solid through the complete -12..+12 degree interval.
This covers continuous angular geometry for the generated idealized CAD solids;
it is NOT hardware, tolerance, load, or physical validation.
"""
import json, math, sys, subprocess
from pathlib import Path
import cadquery as cq
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.gp import gp_Ax1, gp_Dir, gp_Pnt

ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/"cad/parts"; SUSP=ROOT/"cad/suspension_concept"
REPORT=ROOT/"reports/AI_HOME_SUSPENSION_CONTINUOUS_BREP_SWEEP_QA.json"
STATIC_NAMES=["01_structural_chassis.step","02_lower_tray.step","03_battery_envelope_REFERENCE.step","04_compute_envelope_REFERENCE.step","05_body_shell.step","06_top_cover.step","07_front_sensor_pod_REFERENCE.step","08_estop_reference.step"]+[f"{i:02d}_motor_{i-12:02d}_REFERENCE.step" for i in range(13,17)]+[f"{i:02d}_bumper_rail.step" for i in range(17,21)]
TRAVEL=(-12.0,12.0); MIN_CLEARANCE=3.0; VOLUME_EPS=1e-5
(ROOT/"ros2_description/urdf").mkdir(parents=True,exist_ok=True)
subprocess.run([sys.executable,str(ROOT/"build_ai_home_r04.py")],cwd=ROOT,check=True)
subprocess.run([sys.executable,str(ROOT/"suspension_sweep.py")],cwd=ROOT,check=True)
missing=[n for n in STATIC_NAMES if not (PARTS/n).exists()]
if missing: raise RuntimeError(f"Missing static R04 STEP parts: {missing}")
fixed={n:cq.importers.importStep(str(PARTS/n)).val() for n in STATIC_NAMES}
def exact_swept_shape(step_path,pivot):
    # STEP import commonly wraps even a single closed solid in a TopoDS_Compound.
    # BRepPrimAPI_MakeRevol accepts a supported topological primitive/solid, not
    # an arbitrary compound; revolve each imported solid separately, then group.
    imported=cq.importers.importStep(str(step_path)).val()
    source_solids=imported.Solids()
    if not source_solids:
        raise RuntimeError(f"No closed solids in imported STEP: {step_path.name}")
    # The swing-arm capsule includes a spherical pivot end centred on the
    # revolution axis. Revolving a solid that intersects its axis is singular
    # in OpenCascade. The pivot/bearing region is an explicitly excluded,
    # not-yet-designed joint, so remove a documented 0.5 mm numerical axis-singularity core
    # before sweeping the remaining arm body. Full arm geometry is still
    # covered by the independent 1-degree discrete exact-pose audit.
    excluded_joint_radius=0.5 if step_path.name.startswith("swing_arm_") else 0.0
    if excluded_joint_radius:
        cutter=cq.Solid.makeCylinder(
            excluded_joint_radius,100.0,
            cq.Vector(pivot[0]-50.0,pivot[1],pivot[2]),cq.Vector(1,0,0))
        trimmed=[]
        for source_solid in source_solids:
            trimmed.extend(source_solid.cut(cutter).Solids())
        source_solids=trimmed
        if not source_solids:
            raise RuntimeError(f"Pivot-zone exclusion removed entire arm: {step_path.name}")
    start=(pivot[0],pivot[1],pivot[2]); end=(pivot[0]+1.0,pivot[1],pivot[2])
    axis=gp_Ax1(gp_Pnt(*pivot),gp_Dir(1.0,0.0,0.0))
    swept_solids=[]
    for index,source_solid in enumerate(source_solids):
        start_shape=source_solid.rotate(start,end,TRAVEL[0])
        maker=BRepPrimAPI_MakeRevol(start_shape.wrapped,axis,math.radians(TRAVEL[1]-TRAVEL[0]),True)
        if not maker.IsDone():
            raise RuntimeError(f"OpenCascade revolution failed for {step_path.name} solid {index+1}/{len(source_solids)}")
        swept=cq.Shape.cast(maker.Shape())
        if not BRepCheck_Analyzer(swept.wrapped).IsValid():
            raise RuntimeError(f"Invalid exact swept B-rep: {step_path.name} solid {index+1}")
        if not swept.Solids():
            raise RuntimeError(f"Revolution produced no solid: {step_path.name} solid {index+1}")
        swept_solids.extend(swept.Solids())
    result=cq.Compound.makeCompound(swept_solids)
    if not BRepCheck_Analyzer(result.wrapped).IsValid():
        raise RuntimeError(f"Invalid grouped exact swept B-rep: {step_path.name}")
    return result
def check_pair(a,b,meta,findings,distances):
    common=a.intersect(b); volume=common.Volume() if not common.isNull() else 0.0
    if volume>VOLUME_EPS:
        findings.append({**meta,"intersection_volume_mm3":round(volume,6),"status":"COLLISION"}); distances.append(0.0); return
    d=a.distance(b); distances.append(d)
    if d<MIN_CLEARANCE: findings.append({**meta,"clearance_mm":round(d,6),"status":"BELOW_3MM"})
swept={}; fixed_checks=0; findings=[]; distances=[]
for sx in (-1,1):
  for sy in (-1,1):
    tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"; pivot=(sx*105.0,sy*48.0,78.0)
    for kind in ("swing_arm","wheel_envelope"):
      path=SUSP/f"{kind}_{tag}.step"
      if not path.exists(): raise RuntimeError(f"Missing generated STEP: {path}")
      swept[(kind,tag)]=exact_swept_shape(path,pivot)
      for name,target in fixed.items():
        fixed_checks+=1
        check_pair(swept[(kind,tag)],target,{"corner":tag,"moving":kind+"_continuous_exact_BREP","fixed":name},findings,distances)
brackets={}; bracket_checks=0
for sx in (-1,1):
  for sy in (-1,1):
    tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"; p=SUSP/f"pivot_bracket_{tag}.step"
    brackets[tag]=cq.importers.importStep(str(p)).val()
    for name,target in fixed.items():
      bracket_checks+=1
      check_pair(brackets[tag],target,{"corner":tag,"moving":"static_pivot_bracket_STEP","fixed":name},findings,distances)
moving_to_bracket_checks=0
for (kind,tag),moving_shape in swept.items():
  for bracket_tag,bracket_shape in brackets.items():
    if kind=="swing_arm" and tag==bracket_tag: continue
    moving_to_bracket_checks+=1
    check_pair(moving_shape,bracket_shape,{"moving":f"{kind}:{tag}","bracket":bracket_tag},findings,distances)
bracket_pair_checks=0
for i,(ta,ba) in enumerate(brackets.items()):
  for tb,bb in list(brackets.items())[i+1:]:
    bracket_pair_checks+=1; check_pair(ba,bb,{"bracket_a":ta,"bracket_b":tb},findings,distances)
moving_pair_checks=0; items=list(swept.items())
for i,((ka,ta),a) in enumerate(items):
  for (kb,tb),b in items[i+1:]:
    if ta==tb: continue
    moving_pair_checks+=1
    check_pair(a,b,{"moving_a":f"{ka}:{ta}","moving_b":f"{kb}:{tb}"},findings,distances)
interfaces=[]
for tag in brackets:
  interfaces += [{"interface":f"arm-to-own-pivot-bracket:{tag}","status":"NOT_VALIDATED_INTENTIONAL_JOINT_REGION"},
                 {"interface":f"arm-to-wheel-axle:{tag}","status":"NOT_VALIDATED_INTENTIONAL_JOINT_REGION"}]
status="PASS_EXACT_CONTINUOUS_BREP_SWEEP_OF_GENERATED_CONCEPT_SOLIDS" if not findings else "FAIL_COLLISION_OR_CLEARANCE"
report={
 "method":"OpenCascade BRepPrimAPI_MakeRevol exact B-rep revolution of imported generated STEP solids through the full continuous -12..+12 degree interval",
 "units":"mm","travel_deg":list(TRAVEL),"rotation_axis":"X through each generated suspension pivot",
 "moving_solids":len(swept),"static_reference_components":len(fixed),
 "moving_to_static_exact_swept_checks":fixed_checks,"static_bracket_to_reference_checks":bracket_checks,
 "moving_swept_to_bracket_checks":moving_to_bracket_checks,"bracket_to_bracket_checks":bracket_pair_checks,"cross_corner_moving_swept_checks":moving_pair_checks,
 "minimum_clearance_mm":None if not distances else round(min(distances),6),
 "required_clearance_mm":MIN_CLEARANCE,"finding_count":len(findings),"findings":findings,
 "unvalidated_intentional_joint_interfaces":interfaces,
 "continuous_arm_axis_singularity_core_radius_mm":0.5,
 "continuous_arm_axis_singularity_note":"A 0.5 mm coaxial core is removed from the swing-arm STEP solid solely to avoid a singular revolution at the mathematical pivot axis. This is not a designed bearing bore or a validated joint; full untrimmed arm is covered only by the discrete 1-degree pose audit.",
 "status":status,
 "limitations":["Continuous sweep applies to generated idealized concept STEP solids only, not selected hardware.",
 "Same-corner arm/pivot-bracket and arm/wheel axle joint regions are not validated; detailed joint design remains required. A 0.5 mm coaxial numerical core is removed from the continuous arm sweep to avoid a singular revolution; full arm is checked only at discrete 1-degree poses.",
 "No manufacturing tolerances, deflection, contact mechanics, spring/damper, cable/guard geometry or coupled chassis motion.",
 "No load, FEA, fatigue, mass/CG, floor contact, traction, braking, stability or physical test.",
 "A geometric clearance PASS does not establish product safety or manufacturing readiness."],
 "decision":"CONCEPT_GEOMETRY_ONLY_HOLD_FOR_JOINTS_HARDWARE_LOADS_AND_PHYSICAL_VALIDATION"}
REPORT.parent.mkdir(parents=True,exist_ok=True); REPORT.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("moving_to_static_exact_swept_checks","static_bracket_to_reference_checks","moving_swept_to_bracket_checks","bracket_to_bracket_checks","cross_corner_moving_swept_checks","minimum_clearance_mm","finding_count","status","decision")},indent=2))
if findings: sys.exit(2)
