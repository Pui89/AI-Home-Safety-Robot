from pathlib import Path
import json, csv, math
import cadquery as cq
from cadquery import Vector

ROOT=Path(__file__).resolve().parent
# Architecture A: two powered fixed wheels on the rear axle and two passive
# caster wheels on the front axle. Coordinates are a development candidate only.
DRIVE_WHEEL_POSITIONS = ((-120.0, 100.0), (120.0, 100.0))
CASTER_WHEEL_POSITIONS = ((-120.0, -100.0), (120.0, -100.0))
WHEELBASE_MM = 200.0
TRACK_MM = 240.0
MASTER_ENVELOPE_PATH = ROOT.parent / 'AI_HOME_MASTER_ENVELOPE.json'
MASTER_ENVELOPE = json.loads(MASTER_ENVELOPE_PATH.read_text(encoding='utf-8'))
ENVELOPE = MASTER_ENVELOPE['external_envelope']
WIDTH_MM = float(ENVELOPE['width_x_mm'])
DEPTH_MM = float(ENVELOPE['depth_y_mm'])
HEIGHT_MM = float(ENVELOPE['height_z_mm'])
PARTS=ROOT/'cad/parts'; STEPS=ROOT/'cad/step'; REPORTS=ROOT/'reports'
for p in (PARTS,STEPS,REPORTS): p.mkdir(parents=True,exist_ok=True)

# R04 dimension-reconciled concept baseline, mm. Exact outer envelope target 270 x 320 x 304.
def rounded_box(x,y,z,h,r=8,center=(0,0,0)):
    # centered in XY; bottom at center z
    w=cq.Workplane('XY').box(x,y,h,centered=(True,True,False)).translate((center[0],center[1],center[2]))
    try: w=w.edges('|Z').fillet(r)
    except Exception: pass
    return w

def chassis():
    # 180 x 110 x 8 simplified reference plate; z=58..66 (not a production chassis).
    return rounded_box(180,110,8,8,10,(0,0,58)).val()

def lower_tray():
    # shallow battery/electronics tray perimeter walls; z=66..105
    floor=rounded_box(160,100,4,4,8,(0,0,66))
    walls=(cq.Workplane('XY').workplane(offset=70)
           .rect(160,100).extrude(35))
    inner=(cq.Workplane('XY').workplane(offset=70)
           .rect(150,90).extrude(36))
    return floor.union(walls.cut(inner)).val()

def wheel(x,y):
    # Wheel axis X; cylinder default Z, rotate Y 90; center at z=35
    return cq.Solid.makeCylinder(40,25,Vector(x-12.5,y,40),Vector(1,0,0))

def motor(x,y):
    # Reference motor/gearbox envelope for a powered fixed wheel only.
    return rounded_box(42,52,34,34,4,(x,y,105)).val()

def caster_mount(x,y):
    # Simplified passive-caster mounting envelope only; fork, swivel bearing,
    # axle, fasteners and actual caster wheel interface are deliberately absent.
    return rounded_box(24,24,15,15,3,(x,y,88)).val()

def battery():
    return rounded_box(130,75,45,45,6,(0,0,70)).val()

def compute():
    return rounded_box(100,80,30,30,5,(0,0,145)).val()

def body_shell():
    outer=rounded_box(244,285,164,164,18,(0,0,120)) # z 120..284; shortened to fit 304 mm total height
    inner=rounded_box(232,273,158,158,14,(0,0,120)) # cavity open through top/bottom; thin walls
    return outer.cut(inner).val()

def top_cover():
    return rounded_box(244,285,8,8,18,(0,0,HEIGHT_MM-20)).val() # top cover occupies the 8 mm band below the E-stop cap

def bumper_rails():
    # four perimeter rails define exact outer width=270 and depth=320 mm.
    parts=[]
    half_w, half_d = WIDTH_MM / 2.0, DEPTH_MM / 2.0
    rail_z = HEIGHT_MM - 29.0
    parts.append(rounded_box(WIDTH_MM-8,8,18,18,3,(0,-half_d+4,rail_z)).val())
    parts.append(rounded_box(WIDTH_MM-8,8,18,18,3,(0,half_d-4,rail_z)).val())
    parts.append(rounded_box(8,DEPTH_MM-22,18,18,3,(-half_w+4,0,rail_z)).val())
    parts.append(rounded_box(8,DEPTH_MM-22,18,18,3,(half_w-4,0,rail_z)).val())
    return parts

def sensor_bar():
    # front-facing sensor pod inside envelope
    pod=rounded_box(92,11,30,30,5,(0,-154.5,240))
    # camera apertures facing -Y: bores along Y
    for x in (-24,24):
        bore=(cq.Workplane('XZ').workplane(offset=149).center(x,240).circle(7).extrude(11))
        pod=pod.cut(bore)
    return pod.val()

def estop():
    # low-profile E-stop reference cap at rear top, within envelope
    collar=cq.Workplane('XY').workplane(offset=HEIGHT_MM-12).center(0,120).circle(13).extrude(6)
    cap=cq.Workplane('XY').workplane(offset=HEIGHT_MM-6).center(0,120).circle(16).extrude(6)
    return collar.union(cap).val()

parts={
 '01_structural_chassis.step':chassis(),
 '02_lower_tray.step':lower_tray(),
 '03_battery_envelope_REFERENCE.step':battery(),
 '04_compute_envelope_REFERENCE.step':compute(),
 '05_body_shell.step':body_shell(),
 '06_top_cover.step':top_cover(),
 '07_front_sensor_pod_REFERENCE.step':sensor_bar(),
 '08_estop_reference.step':estop(),
}
for i,(x,y) in enumerate(DRIVE_WHEEL_POSITIONS,1):
    parts[f'{8+i:02d}_wheel_{i:02d}_DRIVE_REFERENCE.step']=wheel(x,y)
    mx=(-80 if x < 0 else 80)
    parts[f'{12+i:02d}_motor_{i:02d}_REFERENCE.step']=motor(mx,y)

for i,(x,y) in enumerate(CASTER_WHEEL_POSITIONS,1):
    wheel_number=i+2
    parts[f'{8+wheel_number:02d}_wheel_{wheel_number:02d}_CASTER_REFERENCE.step']=wheel(x,y)
    parts[f'{14+i:02d}_caster_mount_{i:02d}_REFERENCE.step']=caster_mount(x,y)
for i,s in enumerate(bumper_rails(),17): parts[f'{i:02d}_bumper_rail.step']=s

colors={
 '01_structural_chassis.step':(0.18,0.30,0.29,1), '02_lower_tray.step':(0.34,0.40,0.40,1),
 '03_battery_envelope_REFERENCE.step':(0.48,0.52,0.56,1),'04_compute_envelope_REFERENCE.step':(0.55,0.58,0.60,1),
 '05_body_shell.step':(0.04,0.32,0.32,0.72),'06_top_cover.step':(0.05,0.26,0.28,1),
 '07_front_sensor_pod_REFERENCE.step':(0.12,0.22,0.24,1),'08_estop_reference.step':(0.78,0.12,0.12,1)}
asm=cq.Assembly(name='PUI89_AI_HOME_R04_COMPACT_4W')
for name,shape in parts.items():
    cq.exporters.export(shape,str(PARTS/name))
    col=colors.get(name,(0.10,0.20,0.17,1))
    asm.add(shape,name=name.replace('.step',''),color=cq.Color(*col))
asm.save(str(STEPS/'PUI89_AI_HOME_MASTER_ASM_R04.step'))
# Compound export for broad CAD import compatibility
compound=cq.Compound.makeCompound(list(parts.values()))
cq.exporters.export(compound,str(STEPS/'PUI89_AI_HOME_MASTER_COMPOUND_R04.step'))

# BOM explicitly separates reference envelopes from approved hardware
rows=[]
for name in parts:
    category='Reference envelope – not selected/approved' if 'REFERENCE' in name else 'Concept structural geometry'
    rows.append([name,category,'TBD','TBD','NOT VERIFIED','Do not procure from this CAD release'])
with (REPORTS/'PUI89_AI_HOME_BOM_R04.csv').open('w',newline='') as f:
    w=csv.writer(f); w.writerow(['CAD Part','Classification','Manufacturer / exact P/N','Material','COO status','Procurement status']); w.writerows(rows)

# Geometric bounding-box audit only; no collision/strength certification.
allbox=compound.BoundingBox()
report={
 'release':'R04 Architecture A four-wheel indoor reference CAD',
 'units':'mm',
 'target_envelope_mm':{'width':WIDTH_MM,'depth':DEPTH_MM,'height':HEIGHT_MM},
 'drive_architecture':'A_DEVELOPMENT_CANDIDATE',
 'wheel_count':4,\n 'wheel_diameter_mm':80,
 'powered_fixed_wheel_count':2,
 'passive_caster_wheel_count':2,
 'drive_motor_reference_count':2,
 'passive_caster_mount_reference_count':2,
 'drive_wheel_positions_mm':[list(p) for p in DRIVE_WHEEL_POSITIONS],
 'caster_wheel_positions_mm':[list(p) for p in CASTER_WHEEL_POSITIONS],
 'wheelbase_mm':WHEELBASE_MM,
 'track_mm':TRACK_MM,\n 'static_chassis_ground_clearance_mm':58,\n 'architecture_status':'DEVELOPMENT_CANDIDATE_NOT_FROZEN',
 'actual_geometry_bbox_mm':{'width':round(allbox.xlen,2),'depth':round(allbox.ylen,2),'height':round(allbox.zlen,2),
                            'xmin':round(allbox.xmin,2),'xmax':round(allbox.xmax,2),'ymin':round(allbox.ymin,2),'ymax':round(allbox.ymax,2),'zmin':round(allbox.zmin,2),'zmax':round(allbox.zmax,2)},
 'part_count':len(parts), 'individual_step_exports':len(parts),
 'geometry_scope':'Concept geometry and reference envelopes only',
 'checks':{'STEP_export':'PASS','exact_envelope_match':'PASS' if all(round(v,2)==t for v,t in [(allbox.xlen,WIDTH_MM),(allbox.ylen,DEPTH_MM),(allbox.zlen,HEIGHT_MM)]) else 'FAIL',
           'collision_clearance':'PENDING_SEPARATE_PAIRWISE_AUDIT','mass_properties':'NOT VERIFIED','structural_analysis':'NOT TESTED','traction_braking_stability':'NOT TESTED','COO':'NOT VERIFIED','manufacturing_release':'NOT APPROVED'},
 'mass_target_kg':[4,6], 'maximum_design_ceiling_kg':10, 'payload':'TBD after structural, traction, braking and stability calculations',
 'mobility':'Architecture A development candidate: two powered fixed wheels + two passive caster wheels; four wheels total; motor-to-wheel and caster swivel/fork interfaces remain NOT MODELED; surface capability NOT VERIFIED'
}
(REPORTS/'PUI89_AI_HOME_R04_GEOMETRY_REPORT.json').write_text(json.dumps(report,indent=2))

# Architecture A reference URDF: two powered fixed wheels plus two passive casters.
# Primitive reference kinematics only; no controller, actuator, caster fork, brake,
# measured inertial data or hardware validation is represented.
urdf='''<?xml version="1.0"?>\n<robot name="pui89_ai_home_r04_architecture_a">\n  <link name="base_footprint"/>\n  <link name="base_link"><visual><origin xyz="0 0 0.062"/><geometry><box size="0.18 0.11 0.008"/></geometry></visual><collision><origin xyz="0 0 0.062"/><geometry><box size="0.18 0.11 0.008"/></geometry></collision><inertial><origin xyz="0 0 0.12"/><mass value="5.0"/> <!-- placeholder only; replace with measured assembly mass --><inertia ixx="0.03" ixy="0" ixz="0" iyy="0.03" iyz="0" izz="0.04"/></inertial></link>\n  <joint name="base_fixed" type="fixed"><parent link="base_footprint"/><child link="base_link"/><origin xyz="0 0 0"/></joint>\n'''
for i,(x,y) in enumerate(DRIVE_WHEEL_POSITIONS,1):
    urdf+=f'''  <link name="drive_wheel_{i}_link"><visual><origin rpy="1.5707963 0 0"/><geometry><cylinder radius="0.040" length="0.025"/></geometry></visual><collision><origin rpy="1.5707963 0 0"/><geometry><cylinder radius="0.040" length="0.025"/></geometry></collision><inertial><mass value="0.20"/><inertia ixx="0.0002" ixy="0" ixz="0" iyy="0.0002" iyz="0" izz="0.0002"/></inertial></link>\n  <joint name="drive_wheel_{i}_joint" type="continuous"><parent link="base_link"/><child link="drive_wheel_{i}_link"/><origin xyz="{x/1000:.3f} {y/1000:.3f} 0.040"/><axis xyz="1 0 0"/></joint>\n'''
for i,(x,y) in enumerate(CASTER_WHEEL_POSITIONS,1):
    urdf+=f'''  <link name="caster_{i}_swivel_link"/>\n  <joint name="caster_{i}_swivel_joint" type="continuous"><parent link="base_link"/><child link="caster_{i}_swivel_link"/><origin xyz="{x/1000:.3f} {y/1000:.3f} 0.060"/><axis xyz="0 0 1"/></joint>\n  <link name="caster_{i}_wheel_link"><visual><origin rpy="1.5707963 0 0"/><geometry><cylinder radius="0.040" length="0.025"/></geometry></visual><collision><origin rpy="1.5707963 0 0"/><geometry><cylinder radius="0.040" length="0.025"/></geometry></collision><inertial><mass value="0.20"/><inertia ixx="0.0002" ixy="0" ixz="0" iyy="0.0002" iyz="0" izz="0.0002"/></inertial></link>\n  <joint name="caster_{i}_wheel_joint" type="continuous"><parent link="caster_{i}_swivel_link"/><child link="caster_{i}_wheel_link"/><origin xyz="0 0 -0.020"/><axis xyz="1 0 0"/></joint>\n'''
urdf+='</robot>\n'
urdf_path=ROOT/'ros2_description/urdf/ai_home_r04.urdf'
urdf_path.parent.mkdir(parents=True,exist_ok=True)
urdf_path.write_text(urdf,encoding='utf-8')
print(json.dumps(report,indent=2))