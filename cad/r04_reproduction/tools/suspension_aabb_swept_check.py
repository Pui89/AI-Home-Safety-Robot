#!/usr/bin/env python3
"""Continuous-angle interval AABB lower-bound screen for idealized R04 suspension envelopes.

Each interval encloses the complete rigid rotation of the pivot-to-axle capsule and
circular wheel envelope between adjacent angular sample boundaries. This is a
conservative broad-phase bound, not exact continuous B-rep swept-volume proof.
"""
import itertools,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PX,PY,PZ=105.0,48.0,78.0
WX,WY,WZ=120.0,100.0,40.0
ARM_R,WHEEL_R,WHEEL_HALF_X,MIN_CLEARANCE=5.0,40.0,12.5,3.0
FIXED={
"structural_chassis":(-90,90,-55,55,58,66),"lower_tray_floor":(-80,80,-50,50,66,70),
"lower_tray_walls":(-80,80,-50,50,70,105),"battery_reference":(-65,65,-37.5,37.5,70,115),
"compute_reference":(-50,50,-40,40,145,175),"motor_LF_reference":(-101,-59,-126,-74,105,139),
"motor_RF_reference":(59,101,-126,-74,105,139),"motor_LR_reference":(-101,-59,74,126,105,139),
"motor_RR_reference":(59,101,74,126,105,139),"body_shell":(-122,122,-142.5,142.5,120,284),
"top_cover":(-122,122,-142.5,142.5,284,292),"front_sensor_pod":(-46,46,-160,-149,225,255),
"estop_reference":(-16,16,104,136,292,304),"front_bumper":(-131,131,-160,-152,266,284),
"rear_bumper":(-131,131,152,160,266,284),"left_bumper":(-135,-127,-149,149,266,284),
"right_bumper":(127,135,-149,149,266,284)}
def extrema(c,a,b,lo,hi):
    vals=[c+a*math.cos(lo)+b*math.sin(lo),c+a*math.cos(hi)+b*math.sin(hi)]
    root=math.atan2(b,a)
    k0=math.floor((lo-root)/math.pi)-1
    k1=math.ceil((hi-root)/math.pi)+1
    for k in range(k0,k1+1):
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
        for moving_name,moving_box in (("swing_arm_capsule_interval_AABB",arm),("wheel_interval_AABB",wheel)):
            for fixed_name,fixed_box in FIXED.items():
                d=gap(moving_box,fixed_box); lower.append(d)
                if d<MIN_CLEARANCE:
                    findings.append({"corner":f"{sx}:{sy}","angle_interval_deg":[start,end],"moving":moving_name,"fixed":fixed_name,
                                     "aabb_gap_lower_bound_mm":round(d,6),"status":"AABB_OVERLAP_OR_BELOW_3MM"})
bracket_findings=[]
for sx,sy in itertools.product((-1,1),repeat=2):
    for dx in (-7,7):
        bb=(sx*PX+dx-2,sx*PX+dx+2,sy*PY-11,sy*PY+11,PZ-10,PZ+8)
        for name,fix in FIXED.items():
            d=gap(bb,fix)
            if d<MIN_CLEARANCE: bracket_findings.append({"corner":f"{sx}:{sy}","plate_dx":dx,"fixed":name,"gap_mm":round(d,6)})
report={
 "scope":"Conservative analytic interval AABB lower-bound enclosure for every continuous angular interval, plus static pivot-bracket cheeks",
 "units":"mm","pivot_x_mm":[-PX,PX],"pivot_y_mm":[-PY,PY],"pivot_z_mm":PZ,
 "travel_deg":[-12,12],"interval_width_deg":1,"corners":4,"intervals_per_corner":24,
 "continuous_angle_intervals":interval_count,"fixed_component_envelopes":len(FIXED),
 "interval_pair_screen_count":interval_count*2*len(FIXED),
 "minimum_interval_aabb_gap_lower_bound_mm":round(min(lower),6),
 "required_clearance_mm":MIN_CLEARANCE,"interval_candidates_below_clearance":len(findings),
 "bracket_candidates_below_clearance":len(bracket_findings),
 "interval_findings":findings,"bracket_findings":bracket_findings,
 "limitations":[
  "Analytic interval AABBs conservatively enclose idealized capsule and wheel envelopes over each angular interval; this is not exact B-rep swept-volume proof.",
  "Fixed component AABBs are manually transcribed from the current R04 builder and must be regenerated/compared against actual STEP bounds before manufacturing use.",
  "Excludes tolerances, deflection, detailed joints, bearing/axle/fasteners, spring/damper, cables, guards, tyre deformation and coupled chassis motion.",
  "No load, FEA, fatigue, floor contact, traction, braking, stability or physical tests."
 ],
 "status":"PASS_CONSERVATIVE_CONTINUOUS_INTERVAL_AABB_SCREEN" if not findings and not bracket_findings else "HOLD_REVIEW_INTERVAL_CANDIDATES"
}
(ROOT/"reports").mkdir(exist_ok=True)
(ROOT/"reports/AI_HOME_SUSPENSION_AABB_SWEPT_QA.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("continuous_angle_intervals","interval_pair_screen_count","minimum_interval_aabb_gap_lower_bound_mm","interval_candidates_below_clearance","bracket_candidates_below_clearance","status")},indent=2))
