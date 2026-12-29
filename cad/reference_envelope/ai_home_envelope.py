#!/usr/bin/env python3
"""Parametric AI HOME keep-in envelope reference; NOT a component assembly or production CAD.
Coordinate system: X width, Y depth, Z height; floor datum Z=0.
"""
from pathlib import Path
import argparse
import cadquery as cq
WIDTH_MM, DEPTH_MM, HEIGHT_MM = 270.0, 320.0, 304.0

def build_reference_envelope():
    shape=cq.Workplane("XY").box(WIDTH_MM,DEPTH_MM,HEIGHT_MM,centered=(True,True,False)).val()
    assembly=cq.Assembly(name="AI_HOME_REFERENCE_ENVELOPE_NOT_FOR_MANUFACTURE")
    assembly.add(shape,name="A00_KEEP_IN_ENVELOPE",color=cq.Color(0.65,0.72,0.82))
    return assembly,shape

def validate_shape(shape):
    bb=shape.BoundingBox()
    r={"valid_solid":shape.isValid(),"solid_count":len(shape.Solids()),"width_mm":bb.xlen,
       "depth_mm":bb.ylen,"height_mm":bb.zlen,"floor_datum_z_min_mm":bb.zmin,
       "center_x_mm":(bb.xmin+bb.xmax)/2,"center_y_mm":(bb.ymin+bb.ymax)/2}
    assert r["valid_solid"] and r["solid_count"]==1
    assert abs(r["width_mm"]-WIDTH_MM)<1e-6 and abs(r["depth_mm"]-DEPTH_MM)<1e-6
    assert abs(r["height_mm"]-HEIGHT_MM)<1e-6 and abs(r["floor_datum_z_min_mm"])<1e-6
    assert abs(r["center_x_mm"])<1e-6 and abs(r["center_y_mm"])<1e-6
    return r

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--step",type=Path,required=True); p.add_argument("--report",type=Path,required=True)
    a=p.parse_args(); assy,shape=build_reference_envelope(); checks=validate_shape(shape)
    a.step.parent.mkdir(parents=True,exist_ok=True); assy.save(str(a.step),exportType="STEP")
    a.report.write_text("AI HOME REFERENCE ENVELOPE — NOT FOR MANUFACTURE\nSingle keep-in envelope solid only; no component geometry, interfaces, material, tolerances, or BOM.\n"+"\n".join(f"{k}: {v}" for k,v in checks.items())+"\n",encoding="utf-8")
    print(a.report.read_text(encoding="utf-8"))
if __name__=="__main__": main()
