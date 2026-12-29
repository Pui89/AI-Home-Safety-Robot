"""AI HOME first-order drive and duty screen. Not a thermal model."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Inputs:
    mass_kg:float=6.0; gravity_m_s2:float=9.80665; grade_pct:float=5.0; acceleration_m_s2:float=.20
    rolling_resistance:float=.02; design_factor:float=1.5; wheel_radius_m:float=.038; driven_wheels:int=4
    gearbox_efficiency:float=.75; motor_nominal_torque_nm:float=.00536; motor_nominal_current_a:float=.65
    motor_stall_current_a:float=1.48; gear_ratio:float=100.0; motor_nominal_speed_rpm:float=3760.0
    def validate(self):
        if min(self.mass_kg,self.gravity_m_s2,self.wheel_radius_m,self.gear_ratio)<=0: raise ValueError("positive mass, gravity, radius and ratio required")
        if self.driven_wheels not in (2,4): raise ValueError("driven_wheels must be 2 or 4")
        if not 0<self.gearbox_efficiency<=1: raise ValueError("efficiency must be in (0,1]")
        if min(self.grade_pct,self.acceleration_m_s2,self.rolling_resistance)<0 or self.design_factor<1: raise ValueError("invalid load/factor")
def calculate(x:Inputs):
    x.validate(); force=x.mass_kg*x.gravity_m_s2*(x.grade_pct/100+x.rolling_resistance)+x.mass_kg*x.acceleration_m_s2
    total=force*x.wheel_radius_m*x.design_factor; per=total/x.driven_wheels; mt=per/(x.gear_ratio*x.gearbox_efficiency)
    current=x.motor_nominal_current_a*mt/x.motor_nominal_torque_nm; speed=x.motor_nominal_speed_rpm/x.gear_ratio*2*3.141592653589793/60*x.wheel_radius_m
    return {"tractive_force_n":force,"design_total_wheel_torque_nm":total,"per_driven_wheel_torque_nm":per,"estimated_motor_torque_nm":mt,"estimated_motor_current_a":current,"nominal_current_ratio":current/x.motor_nominal_current_a,"stall_current_ratio":current/x.motor_stall_current_a,"screening_wheel_speed_m_s":speed,"motor_nominal_torque_margin_ratio":x.motor_nominal_torque_nm*x.gear_ratio*x.gearbox_efficiency/per,"thermal_model_status":"NOT_ESTABLISHED_NO_RTHETA_OR_THERMAL_TIME_CONSTANT","screening_only":True}
def load_distribution(mass_kg,cg_x_m,wheelbase_m,cg_y_m,track_m):
    if min(mass_kg,wheelbase_m,track_m)<=0: raise ValueError("positive mass/wheelbase/track required")
    if not 0<=cg_x_m<=wheelbase_m or abs(cg_y_m)>track_m/2: raise ValueError("CG outside support polygon")
    w=mass_kg*9.80665; rear=w*(wheelbase_m-cg_x_m)/wheelbase_m; front=w*cg_x_m/wheelbase_m
    left=.5-cg_y_m/track_m; right=.5+cg_y_m/track_m
    return {"rear_left_n":rear*left,"rear_right_n":rear*right,"front_left_n":front*left,"front_right_n":front*right,"total_n":w,"status":"IDEAL_STATIC_ONLY"}
def duty_current_screen(current_a,on_seconds,off_seconds,cycles):
    if current_a<0 or on_seconds<=0 or off_seconds<0 or cycles<=0: raise ValueError("invalid duty inputs")
    return {"rms_current_a":current_a*(on_seconds/(on_seconds+off_seconds))**.5,"peak_current_a":current_a,"cycles":cycles,"status":"RMS_CURRENT_ONLY_NOT_THERMAL_PASS"}
