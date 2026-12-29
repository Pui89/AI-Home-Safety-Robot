"""AI HOME first-order drive screening; not a motor selection or safety calculation."""
import csv,itertools,math
from pathlib import Path
OUT=Path(__file__).resolve().parent.parent/"cad"
G=9.80665
def drive_screen(mass_kg,wheel_radius_m,driven_wheels,speed_mps,accel_mps2,grade_fraction,crr,efficiency,design_factor):
    v=[mass_kg,wheel_radius_m,speed_mps,accel_mps2,grade_fraction,crr,efficiency,design_factor]
    if not all(math.isfinite(x) for x in v): raise ValueError("inputs must be finite")
    if mass_kg<=0 or wheel_radius_m<=0 or speed_mps<0 or accel_mps2<0: raise ValueError("invalid mass/radius/speed/acceleration")
    if not isinstance(driven_wheels,int) or driven_wheels not in (2,4): raise ValueError("driven_wheels must be 2 or 4")
    if grade_fraction<0 or crr<0 or not 0<efficiency<=1 or design_factor<1: raise ValueError("invalid grade/CRR/efficiency/factor")
    force=mass_kg*G*(grade_fraction+crr)+mass_kg*accel_mps2
    torque=force*wheel_radius_m
    per=torque/driven_wheels*design_factor/efficiency
    rpm=speed_mps/(2*math.pi*wheel_radius_m)*60
    power=force*speed_mps*design_factor/efficiency
    return force,torque,per,rpm,power
def ideal_stop(v,t):
    if not math.isfinite(v) or not math.isfinite(t) or v<0 or t<=0: raise ValueError("invalid stop inputs")
    return v/t,0.5*v*t
if __name__=="__main__":
    rows=[]
    for m,r,n,g,c,e in itertools.product([4.,6.,10.],[.035,.038,.05],[2,4],[0.,.05,.10],[.01,.02,.04],[.65,.8,.9]):
        f,t,p,rpm,w=drive_screen(m,r,n,.30,.20,g,c,e,1.5)
        rows.append(dict(mass_kg=m,wheel_radius_mm=r*1000,driven_wheels=n,grade_pct=g*100,crr_assumption=c,efficiency_assumption=e,tractive_force_N=round(f,4),total_wheel_torque_Nm=round(t,4),design_output_torque_per_driven_wheel_Nm=round(p,4),wheel_speed_rpm=round(rpm,2),aggregate_input_power_W_ideal=round(w,3)))
    OUT.mkdir(parents=True,exist_ok=True)
    with open(OUT/"P89_AI_HOME_DRIVE_SENSITIVITY.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    print("486 sensitivity cases generated")
