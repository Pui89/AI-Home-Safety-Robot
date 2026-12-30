#!/usr/bin/env python3
"""Conservative continuous-angle AABB enclosure screen for all R04 suspension modules.

Moving envelopes are analytically bounded over every 1-degree interval.
The full arm segment includes both the fixed pivot and moving axle endpoint.
Static and pivot-bracket bounds are read from generated STEP solids.
This is a conservative broad-phase clearance proof, not exact swept B-rep.
"""
import itertools
import json
import math
from pathlib import Path
import cadquery as cq

ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/"cad/parts"
SUSP=ROOT/"cad/suspension_concept"
PX,PY,PZ=105.0,48.0,78.0
WX,WY,WZ=120.0,100.0,40.0
ARM_R,WHEEL_R,WHEEL_HALF_X,MIN_CLEARANCE=5.0,40.0,12.5,3.0
STATIC_NAMES=[
 "01_structural_chassis.step","02_lower_tray.step",
 "03_battery_envelope_REFERENCE.step","04_compute_envelope_REFERENCE.step",
 "05_body_shell.step","06_top_cover.step","07_front_sensor_pod_REFERENCE.step",
 "08_estop_reference.step"
]+[f"{i:02d}_motor_{i-12:02d}_REFERENCE.step" for i in range(13,17)]+[
 f"{i:02d}_bumper_rail.step" for i in range(17,21)
]

def shape_box(shape):
    b=shape.BoundingBox()
    return (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)

def extrema(c,a,b,lo,hi):
    vals=[
      c+a*math.cos(lo)+b*math.sin(lo),
      c+a*math.cos(hi)+b*math.sin(hi)
    ]
    root=math.atan2(b,a)
    for k in range(math.floor((lo-root)/math.pi)-1,math.ceil((hi-root)/math.pi)+2):
        t=root+k*math.pi
        if lo<=t<=hi:
            vals.append(c+a*math.cos(t)+b*math.sin(t))
    return min(vals),max(vals)

def arc_bounds(pivot_y,pivot_z,axle_y,axle_z,lo_deg,hi_deg):
    dy,dz=axle_y-pivot_y,axle_z-pivot_z
    lo,hi=math.radians(lo_deg),math.radians(hi_deg)
    ymin,ymax=extrema(pivot_y,dy,-dz,lo,hi)
    zmin,zmax=extrema(pivot_z,dz,dy,lo,hi)
    return ymin,ymax,zmin,zmax

def gap(a,b):
    ds=(
      max(0.0,a[0]-b[1],b[0]-a[1]),
      max(0.0,a[2]-b[3],b[2]-a[3]),
      max(0.0,a[4]-b[5],b[4]-a[5])
    )
    return math.sqrt(sum(v*v for v in ds))

def wheel_sweep_to_bracket_lower_bound(wheel_box,bracket_box,corner):
    # The wheel centre follows a circular arc about its X-axis pivot. Its
    # full-rotation swept yz envelope is an annulus; using the full annulus
    # (rather than the 1-degree sector) is a conservative superset.
    sx=-1 if corner.startswith("L") else 1
    sy=-1 if corner.endswith("F") else 1
    pivot_y,pivot_z=sy*PY,PZ
    axle_y,axle_z=sy*WY,WZ
    orbit_radius=math.hypot(axle_y-pivot_y,axle_z-pivot_z)
    inner=max(0.0,orbit_radius-WHEEL_R)
    outer=orbit_radius+WHEEL_R
    ylo,yhi,zlo,zhi=bracket_box[2],bracket_box[3],bracket_box[4],bracket_box[5]
    dy_min=0.0 if ylo<=pivot_y<=yhi else min(abs(ylo-pivot_y),abs(yhi-pivot_y))
    dz_min=0.0 if zlo<=pivot_z<=zhi else min(abs(zlo-pivot_z),abs(zhi-pivot_z))
    r_min=math.hypot(dy_min,dz_min)
    r_max=math.hypot(max(abs(ylo-pivot_y),abs(yhi-pivot_y)),
                     max(abs(zlo-pivot_z),abs(zhi-pivot_z)))
    if r_min>outer:
        radial_gap=r_min-outer
    elif r_max<inner:
        radial_gap=inner-r_max
    else:
        radial_gap=0.0
    dx=max(0.0,wheel_box[0]-bracket_box[1],bracket_box[0]-wheel_box[1])
    return math.hypot(dx,radial_gap),{
      "wheel_orbit_radius_mm":round(orbit_radius,6),
      "wheel_sweep_inner_radius_mm":round(inner,6),
      "bracket_radial_max_mm":round(r_max,6),
      "radial_clearance_lower_bound_mm":round(radial_gap,6),
      "axial_clearance_lower_bound_mm":round(dx,6)
    }

missing=[n for n in STATIC_NAMES if not (PARTS/n).exists()]
if missing:
    raise RuntimeError(f"Missing generated static STEP parts: {missing}; run discrete B-rep workflow first")
FIXED={n:shape_box(cq.importers.importStep(str(PARTS/n)).val()) for n in STATIC_NAMES}

findings=[]
distances=[]
moving_boxes=[]
interval_count=0
for sx,sy in itertools.product((-1,1),repeat=2):
    tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"
    pivot_y,pivot_z=sy*PY,PZ
    axle_y,axle_z=sy*WY,WZ
    axle_x=sx*WX
    pivot_x=sx*PX
    for start in range(-12,12):
        end=start+1
        interval_count+=1
        ymin,ymax,zmin,zmax=arc_bounds(pivot_y,pivot_z,axle_y,axle_z,start,end)
        # Capsule arm bounds must include the complete pivot-to-axle segment,
        # not merely the moving axle endpoint.
        arm=(
          min(pivot_x,axle_x)-ARM_R,
          max(pivot_x,axle_x)+ARM_R,
          min(pivot_y,ymin)-ARM_R,
          max(pivot_y,ymax)+ARM_R,
          min(pivot_z,zmin)-ARM_R,
          max(pivot_z,zmax)+ARM_R
        )
        wheel=(
          axle_x-WHEEL_HALF_X,axle_x+WHEEL_HALF_X,
          ymin-WHEEL_R,ymax+WHEEL_R,
          zmin-WHEEL_R,zmax+WHEEL_R
        )
        for kind,bounds in (("swing_arm_interval_AABB",arm),("wheel_interval_AABB",wheel)):
            entry={"kind":kind,"corner":tag,"angle_interval_deg":[start,end],"bounds":bounds}
            moving_boxes.append(entry)
            for fixed_name,fixed_bounds in FIXED.items():
                d=gap(bounds,fixed_bounds)
                distances.append(d)
                if d<MIN_CLEARANCE:
                    findings.append({
                      "check":"moving_to_static",
                      "corner":tag,"angle_interval_deg":[start,end],
                      "moving":kind,"fixed":fixed_name,
                      "aabb_gap_lower_bound_mm":round(d,6),
                      "status":"AABB_OVERLAP_OR_BELOW_3MM"
                    })

# Import each pivot bracket and retain the two individual cheek bounds.
bracket_bounds={}
bracket_findings=[]
bracket_static_checks=0
for sx,sy in itertools.product((-1,1),repeat=2):
    tag=f"{'L' if sx<0 else 'R'}_{'F' if sy<0 else 'R'}"
    path=SUSP/f"pivot_bracket_{tag}.step"
    if not path.exists():
        raise RuntimeError(f"Missing generated bracket STEP: {path.name}")
    shape=cq.importers.importStep(str(path)).val()
    solids=shape.Solids()
    if len(solids)!=2:
        raise RuntimeError(f"Expected 2 pivot cheek solids in {path.name}; found {len(solids)}")
    bracket_bounds[tag]=[shape_box(s) for s in solids]
    for plate_index,bounds in enumerate(bracket_bounds[tag],1):
        for fixed_name,fixed_bounds in FIXED.items():
            bracket_static_checks+=1
            d=gap(bounds,fixed_bounds)
            distances.append(d)
            if d<MIN_CLEARANCE:
                bracket_findings.append({
                  "check":"bracket_to_static","corner":tag,"plate_index":plate_index,
                  "fixed":fixed_name,"aabb_gap_lower_bound_mm":round(d,6)
                })

# Check every moving interval against all bracket cheeks, except the same-corner
# arm/pivot interface which is an intentional but not yet engineered joint.
moving_bracket_checks=0
for moving in moving_boxes:
    for bracket_tag,plates in bracket_bounds.items():
        if moving["kind"]=="swing_arm_interval_AABB" and moving["corner"]==bracket_tag:
            continue
        for plate_index,plate_bounds in enumerate(plates,1):
            moving_bracket_checks+=1
            radial_evidence=None
            if moving["kind"]=="wheel_interval_AABB" and moving["corner"]==bracket_tag:
                d,radial_evidence=wheel_sweep_to_bracket_lower_bound(
                    moving["bounds"],plate_bounds,moving["corner"])
            else:
                d=gap(moving["bounds"],plate_bounds)
            distances.append(d)
            if d<MIN_CLEARANCE:
                findings.append({
                  "check":"moving_to_pivot_bracket",
                  "moving_corner":moving["corner"],
                  "angle_interval_deg":moving["angle_interval_deg"],
                  "moving":moving["kind"],
                  "bracket_corner":bracket_tag,"plate_index":plate_index,
                  "aabb_or_radial_gap_lower_bound_mm":round(d,6),
                  "radial_annulus_evidence":radial_evidence,
                  "status":"AABB_OVERLAP_OR_BELOW_3MM"
                })

# Check all different-corner bracket pairs.
bracket_pair_checks=0
bracket_tags=list(bracket_bounds)
for i,tag_a in enumerate(bracket_tags):
    for tag_b in bracket_tags[i+1:]:
        for ia,box_a in enumerate(bracket_bounds[tag_a],1):
            for ib,box_b in enumerate(bracket_bounds[tag_b],1):
                bracket_pair_checks+=1
                d=gap(box_a,box_b)
                distances.append(d)
                if d<MIN_CLEARANCE:
                    bracket_findings.append({
                      "check":"bracket_to_bracket","bracket_a":tag_a,"plate_a":ia,
                      "bracket_b":tag_b,"plate_b":ib,
                      "aabb_gap_lower_bound_mm":round(d,6)
                    })

# All suspension corners can articulate independently. Compare every interval
# pair across different corners; same-corner arm/wheel axle interface is excluded.
moving_pair_checks=0
for a,b in itertools.combinations(moving_boxes,2):
    if a["corner"]==b["corner"]:
        continue
    moving_pair_checks+=1
    d=gap(a["bounds"],b["bounds"])
    distances.append(d)
    if d<MIN_CLEARANCE:
        findings.append({
          "check":"cross_corner_moving_pair",
          "moving_a":a["kind"],"corner_a":a["corner"],"interval_a":a["angle_interval_deg"],
          "moving_b":b["kind"],"corner_b":b["corner"],"interval_b":b["angle_interval_deg"],
          "aabb_gap_lower_bound_mm":round(d,6),
          "status":"AABB_OVERLAP_OR_BELOW_3MM"
        })

all_bracket_findings=len(bracket_findings)
all_findings=len(findings)+all_bracket_findings
report={
 "scope":"Analytic continuous-angle interval AABB lower-bound enclosure for full idealized arm capsules and wheel envelopes; static and bracket bounds extracted from generated STEP solids",
 "units":"mm","travel_deg":[-12,12],"interval_width_deg":1,
 "corners":4,"intervals_per_corner":24,"continuous_angle_intervals":interval_count,
 "moving_interval_envelopes":len(moving_boxes),
 "fixed_component_envelopes":len(FIXED),
 "static_bounds_source":"Bounding boxes extracted from 16 generated static STEP files by CadQuery",
 "bracket_bounds_source":"Two individual cheek-solid bounding boxes extracted from each generated pivot_bracket STEP",
 "moving_to_static_screen_count":interval_count*2*len(FIXED),
 "bracket_to_static_screen_count":bracket_static_checks,
 "moving_to_bracket_screen_count":moving_bracket_checks,
 "bracket_to_bracket_screen_count":bracket_pair_checks,\n "same_corner_wheel_to_bracket_method":"Conservative full-annulus radial lower bound combined with X-interval separation; full 360-degree annulus is a superset of the actual +/-12 degree wheel sweep.",
 "cross_corner_moving_interval_pair_screen_count":moving_pair_checks,
 "minimum_aabb_gap_lower_bound_mm":None if not distances else round(min(distances),6),
 "required_clearance_mm":MIN_CLEARANCE,
 "moving_static_or_bracket_findings":len(findings),
 "bracket_findings":all_bracket_findings,
 "finding_count":all_findings,
 "findings":findings,
 "bracket_pair_findings":bracket_findings,
 "limitations":[
  "AABB lower bounds conservatively enclose the full capsule arm segment from fixed pivot to moving axle and the wheel envelope over every angular interval; this is not exact B-rep swept-volume proof.",
  "Moving arm and wheel envelopes use the parametric dimensions that generate the concept STEP; fixed and bracket bounds are extracted directly from generated STEP solids.",
  "Same-corner swing-arm/pivot-bracket and same-corner swing-arm/wheel axle joint regions are excluded as intentional interfaces and remain unvalidated pending detailed joint design.",
  "AABB overlap or gap below 3 mm is a review candidate, not proof of physical collision; resolve with exact geometry and joint design.",
  "Excludes manufacturing tolerances, deflection, bearing/axle/fasteners, spring/damper, cables, guards, tyre deformation and coupled chassis motion.",
  "No load, FEA, fatigue, floor contact, traction, braking, stability or physical tests."
 ],
 "status":"PASS_CONSERVATIVE_CONTINUOUS_INTERVAL_AABB_SCREEN" if all_findings==0 else "HOLD_REVIEW_AABB_CANDIDATES"
}
(ROOT/"reports").mkdir(exist_ok=True)
(ROOT/"reports/AI_HOME_SUSPENSION_AABB_SWEPT_QA.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({
 "summary":{k:report[k] for k in (
  "continuous_angle_intervals","moving_interval_envelopes","moving_to_static_screen_count",
  "bracket_to_static_screen_count","moving_to_bracket_screen_count",
  "bracket_to_bracket_screen_count","cross_corner_moving_interval_pair_screen_count",
  "minimum_aabb_gap_lower_bound_mm","finding_count","status"
 )},
 "findings_by_check":{
  key:sum(1 for item in findings+bracket_findings if item.get("check")==key)
  for key in sorted({item.get("check","unknown") for item in findings+bracket_findings})
 },
 "findings":findings,
 "bracket_findings":bracket_findings
},indent=2))
if all_findings:
    raise SystemExit(2)
