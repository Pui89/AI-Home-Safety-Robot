#!/usr/bin/env python3
"""Conservative AABB lower-bound sweep screen for AI HOME R04 suspension."""
import itertools, json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PIVOT_X=105.0; PIVOT_Y=48.0; PIVOT_Z=78.0
WHEEL_X=120.0; WHEEL_Y=100.0; WHEEL_Z=40.0
ARM_R=5.0; WHEEL_R=40.0; WHEEL_HALF_WIDTH=12.5; MIN_CLEARANCE=3.0
# Source-derived current R04 static component bounds (xmin,xmax,ymin,ymax,zmin,zmax), mm.
FIXED={
 'structural_chassis':(-90,90,-55,55,58,66),
 'lower_tray_floor':(-80,80,-50,50,66,70),
 'lower_tray_walls':(-80,80,-50,50,70,105),
 'battery_reference':(-65,65,-37.5,37.5,70,115),
 'compute_reference':(-50,50,-40,40,145,175),
 'motor_LF_reference':(-101,-59,-126,-74,105,139),
 'motor_RF_reference':(59,101,-126,-74,105,139),
 'motor_LR_reference':(-101,-59,74,126,105,139),
 'motor_RR_reference':(59,101,74,126,105,139),
 'body_shell':(-122,122,-142.5,142.5,120,284),
 'top_cover':(-122,122,-142.5,142.5,284,292),
 'front_sensor_pod':(-46,46,-160,-149,225,255),
 'estop_reference':(-16,16,104,136,292,304),
 'front_bumper':(-131,131,-160,-152,266,284),
 'rear_bumper':(-131,131,152,160,266,284),
 'left_bumper':(-135,-127,-149,149,266,284),
 'right_bumper':(127,135,-149,149,266,284),
}
def rotate_yz(y,z,py,pz,deg):
 t=math.radians(deg);dy=y-py;dz=z-pz
 return py+dy*math.cos(t)-dz*math.sin(t),pz+dy*math.sin(t)+dz*math.cos(t)
def gap(a,b):
 ds=(max(0.0,a[0]-b[1],b[0]-a[1]),max(0.0,a[2]-b[3],b[2]-a[3]),max(0.0,a[4]-b[5],b[4]-a[5]))
 return math.sqrt(sum(x*x for x in ds))
rows=[]; bracket_issues=[]; lower_bounds=[]
for sx,sy in itertools.product((-1,1),repeat=2):
 pivot=(sx*PIVOT_X,sy*PIVOT_Y,PIVOT_Z); axle=(sx*WHEEL_X,sy*WHEEL_Y,WHEEL_Z)
 for deg in range(-12,13):
  wy,wz=rotate_yz(axle[1],axle[2],pivot[1],pivot[2],deg)
  arm=(min(pivot[0],axle[0])-ARM_R,max(pivot[0],axle[0])+ARM_R,
       min(pivot[1],wy)-ARM_R,max(pivot[1],wy)+ARM_R,
       min(pivot[2],wz)-ARM_R,max(pivot[2],wz)+ARM_R)
  wheel=(axle[0]-WHEEL_HALF_WIDTH,axle[0]+WHEEL_HALF_WIDTH,
         wy-WHEEL_R,wy+WHEEL_R,wz-WHEEL_R,wz+WHEEL_R)
  for moving_name,moving_box in (("swing_arm_capsule_AABB",arm),("wheel_cylinder_AABB",wheel)):
   for fixed_name,fixed_box in FIXED.items():
    d=gap(moving_box,fixed_box);lower_bounds.append(d)
    if d<MIN_CLEARANCE:
     rows.append({"corner":f"{sx}:{sy}","angle_deg":deg,"moving":moving_name,"fixed":fixed_name,
                  "aabb_gap_lower_bound_mm":round(d,3),"status":"AABB_OVERLAP" if d==0 else "AABB_GAP_BELOW_3MM"})
for sx,sy in itertools.product((-1,1),repeat=2):
 for dx in (-7,7):
  bb=(sx*PIVOT_X+dx-2,sx*PIVOT_X+dx+2,sy*PIVOT_Y-11,sy*PIVOT_Y+11,PIVOT_Z-10,PIVOT_Z+8)
  for name,fix in FIXED.items():
   d=gap(bb,fix)
   if d<MIN_CLEARANCE: bracket_issues.append({"corner":f"{sx}:{sy}","plate_dx":dx,"fixed":name,"gap_mm":round(d,3)})
report={"scope":"Conservative AABB lower-bound screen of swing-arm and wheel envelopes over discrete travel, plus static pivot-bracket cheeks",
 "units":"mm","pivot_x_mm":[-PIVOT_X,PIVOT_X],"pivot_y_mm":[-PIVOT_Y,PIVOT_Y],"pivot_z_mm":PIVOT_Z,
 "travel_deg":[-12,12],"step_deg":1,"corners":4,"samples_per_corner":25,
 "moving_envelopes_per_sample":2,"fixed_component_envelopes":len(FIXED),
 "swept_pair_screen_count":4*25*2*len(FIXED),
 "minimum_aabb_gap_lower_bound_mm":round(min(lower_bounds),3),
 "required_clearance_mm":MIN_CLEARANCE,"swept_candidates_below_clearance":len(rows),
 "bracket_candidates_below_clearance":len(bracket_issues),"swept_findings":rows,"bracket_findings":bracket_issues,
 "limitations":["AABB lower-bound method: any flagged overlap is a candidate, not proof of solid intersection.",
 "A passing 3 mm AABB gap is conservative for the encoded idealized envelopes, but excludes tolerances, deflection, fasteners, cable routing, seals and detailed CAD features.",
 "Discrete 1-degree sampling; no continuous swept-solid proof.",
 "No spring/damper, coupled chassis motion, tyre deformation, floor contact, terrain, traction, braking, impact or durability physics.",
 "Fixed component bounds are transcribed from current R04 source geometry; the suspension remains a concept envelope."],
 "status":"PASS_CONSERVATIVE_SCREEN" if not rows and not bracket_issues else "HOLD_REVIEW_CANDIDATES"}
(ROOT/"reports").mkdir(exist_ok=True)
(ROOT/"reports/AI_HOME_SUSPENSION_AABB_SWEPT_QA.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("swept_pair_screen_count","minimum_aabb_gap_lower_bound_mm","swept_candidates_below_clearance","bracket_candidates_below_clearance","status")},indent=2))
