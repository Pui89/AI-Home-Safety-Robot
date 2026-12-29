"""AI HOME EVT packaging concept; CadQuery 2.8.x; placeholder keep-outs, not production CAD."""
import cadquery as cq
from pathlib import Path
OUT=Path(__file__).resolve().parent.parent/"cad"
OUT.mkdir(parents=True,exist_ok=True)
P={"W":270.0,"D":320.0,"H":304.0,"wheel_r":38.0,"wheel_w":20.0,
   "wheel_x":125.0,"wheel_y":105.0,"chassis_x":205.0,"chassis_y":250.0,
   "chassis_z":28.0,"chassis_bottom":48.0}
def box(x,y,z,c):
    return cq.Workplane("XY").box(x,y,z).translate(c)
def wheel(r,w,c):
    return cq.Workplane("YZ").circle(r).extrude(w).translate((c[0]-w/2,c[1],c[2]))
a=cq.Assembly(name="P89_AI_HOME_EVT_PACKAGING_CONCEPT")
a.add(box(P["chassis_x"],P["chassis_y"],P["chassis_z"],(0,0,P["chassis_bottom"]+P["chassis_z"]/2)),name="CHASSIS_KEEP_OUT")
for sx in (-1,1):
  for sy in (-1,1):
    x,y=sx*P["wheel_x"],sy*P["wheel_y"]
    a.add(wheel(P["wheel_r"],P["wheel_w"],(x,y,P["wheel_r"])),name=f"WHEEL_KEEP_OUT_{sx}_{sy}")
    a.add(box(48,62,42,(sx*88,sy*78,80)),name=f"CORNER_MODULE_KEEP_OUT_{sx}_{sy}")
a.add(box(118,150,48,(0,-65,105)),name="BATTERY_KEEP_OUT_TBD")
a.add(box(95,72,32,(0,82,110)),name="COMPUTE_KEEP_OUT_TBD")
a.add(box(70,45,22,(0,82,139)),name="SAFETY_CONTROLLER_KEEP_OUT_TBD")
a.add(box(230,260,90,(0,0,205)),name="UPPER_ENCLOSURE_KEEP_OUT")
a.add(box(90,70,19,(0,0,294.5)),name="SENSOR_POD_KEEP_OUT_TBD")
a.save(str(OUT/"P89_AI_HOME_EVT_PACKAGING_CONCEPT.step"))
env=box(P["W"],P["D"],P["H"],(0,0,P["H"]/2))
cq.exporters.export(env,str(OUT/"P89_AI_HOME_OUTER_ENVELOPE_REFERENCE.step"))
print("STEP exports written to",OUT)
