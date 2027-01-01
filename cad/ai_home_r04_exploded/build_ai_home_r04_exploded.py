from pathlib import Path
import json, csv, hashlib
import cadquery as cq
from cadquery import Vector, exporters

ROOT=Path(__file__).resolve().parent
PARTS=ROOT/'cad'/'parts'; REPORTS=ROOT/'reports'
for p in (PARTS,REPORTS): p.mkdir(parents=True,exist_ok=True)
W,D,H=270.0,320.0,304.0

def rounded_box(x,y,z,h,r=8,center=(0,0,0)):
    w=cq.Workplane('XY').box(x,y,h,centered=(True,True,False)).translate(center)
    try: w=w.edges('|Z').fillet(r)
    except Exception: pass
    return w

def chassis(): return rounded_box(180,110,8,8,10,(0,0,58)).val()
def lower_tray():
    floor=rounded_box(160,100,4,4,8,(0,0,66))
    walls=cq.Workplane('XY').workplane(offset=70).rect(160,100).extrude(35)
    inner=cq.Workplane('XY').workplane(offset=70).rect(150,90).extrude(36)
    return floor.union(walls.cut(inner)).val()
def wheel(x,y): return cq.Solid.makeCylinder(40,25,Vector(x-12.5,y,40),Vector(1,0,0))
def motor(x,y): return rounded_box(42,52,34,34,4,(x,y,105)).val()
def battery(): return rounded_box(130,75,45,45,6,(0,0,70)).val()
def compute(): return rounded_box(100,80,30,30,5,(0,0,145)).val()
def body_shell():
    outer=rounded_box(244,285,164,164,18,(0,0,120))
    inner=rounded_box(232,273,158,158,14,(0,0,120))
    return outer.cut(inner).val()
def top_cover(): return rounded_box(244,285,8,8,18,(0,0,H-20)).val()
def bumper_rails():
    out=[]; hw,hd=W/2,D/2; z=H-29
    out.append(rounded_box(W-8,8,18,18,3,(0,-hd+4,z)).val())
    out.append(rounded_box(W-8,8,18,18,3,(0,hd-4,z)).val())
    out.append(rounded_box(8,D-22,18,18,3,(-hw+4,0,z)).val())
    out.append(rounded_box(8,D-22,18,18,3,(hw-4,0,z)).val())
    return out
def sensor_bar():
    pod=rounded_box(92,11,30,30,5,(0,-154.5,240))
    for x in (-24,24):
        bore=cq.Workplane('XZ').workplane(offset=149).center(x,240).circle(7).extrude(11)
        pod=pod.cut(bore)
    return pod.val()
def estop():
    collar=cq.Workplane('XY').workplane(offset=H-12).center(0,120).circle(13).extrude(6)
    cap=cq.Workplane('XY').workplane(offset=H-6).center(0,120).circle(16).extrude(6)
    return collar.union(cap).val()

parts={
 '01_structural_chassis':chassis(), '02_lower_tray':lower_tray(),
 '03_battery_envelope_REFERENCE':battery(), '04_compute_envelope_REFERENCE':compute(),
 '05_body_shell':body_shell(), '06_top_cover':top_cover(),
 '07_front_sensor_pod_REFERENCE':sensor_bar(), '08_estop_reference':estop()
}
for i,(x,y) in enumerate([(-120,-100),(120,-100),(-120,100),(120,100)],1):
    parts[f'{8+i:02d}_wheel_{i:02d}_REFERENCE']=wheel(x,y)
    parts[f'{12+i:02d}_motor_{i:02d}_REFERENCE']=motor(-80 if x<0 else 80,y)
for i,s in enumerate(bumper_rails(),17): parts[f'{i:02d}_bumper_rail']=s

exploded={
 '01_structural_chassis':(0,0,-28), '02_lower_tray':(0,0,-12),
 '03_battery_envelope_REFERENCE':(0,0,38), '04_compute_envelope_REFERENCE':(0,0,72),
 '05_body_shell':(0,0,108), '06_top_cover':(0,0,150),
 '07_front_sensor_pod_REFERENCE':(0,-58,90), '08_estop_reference':(0,0,190),
}
for i,(x,y) in enumerate([(-120,-100),(120,-100),(-120,100),(120,100)],1):
    exploded[f'{8+i:02d}_wheel_{i:02d}_REFERENCE']=(x*0.42,y*0.42,-6)
    exploded[f'{12+i:02d}_motor_{i:02d}_REFERENCE']=(x*0.24,y*0.24,26)
for k,v in {17:(0,-42,112),18:(0,42,112),19:(-42,0,112),20:(42,0,112)}.items():
    exploded[f'{k:02d}_bumper_rail']=v

colors={
 '01_structural_chassis':(0.25,0.34,0.34,1), '02_lower_tray':(0.45,0.49,0.50,1),
 '03_battery_envelope_REFERENCE':(0.55,0.58,0.62,1), '04_compute_envelope_REFERENCE':(0.32,0.48,0.58,1),
 '05_body_shell':(0.04,0.34,0.34,0.62), '06_top_cover':(0.08,0.25,0.29,1),
 '07_front_sensor_pod_REFERENCE':(0.14,0.24,0.27,1), '08_estop_reference':(0.78,0.15,0.13,1)
}
normal=cq.Assembly(name='PUI89_AI_HOME_R04_REFERENCE_ASSEMBLY')
expl=cq.Assembly(name='PUI89_AI_HOME_R04_EXPLODED_REFERENCE_ASSEMBLY')
for name,shape in parts.items():
    exporters.export(shape,str(PARTS/(name+'.step')),exportType='STEP')
    col=colors.get(name,(0.12,0.22,0.19,1))
    normal.add(shape,name=name,color=cq.Color(*col))
    dx,dy,dz=exploded[name]
    expl.add(shape,name=name,loc=cq.Location(Vector(dx,dy,dz)),color=cq.Color(*col))
normal_path=ROOT/'PUI89_AI_HOME_R04_MASTER_ASSEMBLY.step'
expl_path=ROOT/'PUI89_AI_HOME_R04_EXPLODED_ASSEMBLY.step'
normal.save(str(normal_path),exportType='STEP')
expl.save(str(expl_path),exportType='STEP')

rows=[]
for name in parts:
    kind='REFERENCE ENVELOPE — NOT SELECTED / NOT APPROVED' if 'REFERENCE' in name or 'estop' in name else 'CONCEPT STRUCTURAL GEOMETRY'
    rows.append([name,1,kind,'TBD','TBD','UNVERIFIED','NOT FOR PROCUREMENT'])
with (ROOT/'PUI89_AI_HOME_R04_BOM_REFERENCE.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['CAD part','Qty','classification','manufacturer','exact MPN','COO / control evidence','procurement status']); w.writerows(rows)

checks=[]
for p in sorted(PARTS.glob('*.step')):
    sh=cq.importers.importStep(str(p)).val()
    checks.append({'file':p.name,'valid':sh.isValid(),'solid_count':len(sh.Solids()),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
for p in (normal_path,expl_path):
    sh=cq.importers.importStep(str(p)).val()
    checks.append({'file':p.name,'valid':sh.isValid(),'solid_count':len(sh.Solids()),'bbox_mm':[round(sh.BoundingBox().xlen,3),round(sh.BoundingBox().ylen,3),round(sh.BoundingBox().zlen,3)],'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
shape=cq.Compound.makeCompound(list(parts.values())); bb=shape.BoundingBox()
report={
 'cad_baseline':'PUI89 AI HOME R04 reference geometry, sourced from inspected PR #206 development head',
 'configuration_id':'AIH-ENV-270-320-304','units':'mm','nominal_envelope_mm':[270,320,304],
 'normal_geometry_bbox_mm':[round(bb.xlen,3),round(bb.ylen,3),round(bb.zlen,3)],
 'part_count':len(parts),'individual_step_count':len(list(PARTS.glob('*.step'))),
 'exploded_offsets_mm':{k:list(v) for k,v in exploded.items()},'readback_checks':checks,
 'status':'EXPLODED_REFERENCE_CAD_BUILT_AND_STEP_READBACK_CHECKED',
 'limitations':['Exploded offsets are presentation positions, not assembly motion or joint definitions.','Battery, compute, wheels, motors, sensor pod and E-stop remain reference envelopes, not approved manufacturer parts.','No suspension, shafts, bearings, fasteners, PCB, wiring, camera privacy shutters or verified mounts are represented.','No native FreeCAD FCStd created.','No tolerance analysis, mass/CoG, FEA, dynamic swept-volume, physical EVT or manufacturing approval.'],
 'manufacturing_release':'HOLD_NOT_FOR_MANUFACTURE'
}
(REPORTS/'EXPLODED_CAD_BUILD_QA.json').write_text(json.dumps(report,indent=2)+'\\n',encoding='utf-8')
print(json.dumps({'part_count':len(parts),'normal_bbox':[round(bb.xlen,3),round(bb.ylen,3),round(bb.zlen,3)],'readback':checks},indent=2))
