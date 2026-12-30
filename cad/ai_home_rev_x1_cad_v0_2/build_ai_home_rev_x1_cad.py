"""AI HOME Rev X1 reference CAD plus evidence-gated component assembly builder."""
from pathlib import Path
import argparse, hashlib, json, math
import cadquery as cq
from cadquery import exporters, importers

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"output"
W,D,H=270.0,320.0,304.0
HOLD="HOLD_NOT_FOR_MANUFACTURE"
TEMPLATE={"schema_version":1,"units":"mm","coordinate_system":"X width, Y depth, Z up; floor datum Z=0","components":[]}

class GateError(ValueError): pass

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def build_reference_envelope():
    OUT.mkdir(exist_ok=True)
    model=cq.Workplane("XY").box(W,D,H,centered=(True,True,False))
    step=OUT/"AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step"
    exporters.export(model,str(step),exportType="STEP")
    solids=importers.importStep(str(step)).solids().vals()
    if len(solids)!=1 or not solids[0].isValid(): raise RuntimeError("STEP round-trip failed")
    bb=solids[0].BoundingBox()
    expected=(W,D,H,-W/2,W/2,-D/2,D/2,0,H)
    actual=(bb.xlen,bb.ylen,bb.zlen,bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax)
    if actual!=expected: raise RuntimeError("Envelope bounds/datum mismatch")
    if not math.isclose(solids[0].Volume(),W*D*H,rel_tol=0,abs_tol=1e-4): raise RuntimeError("Envelope volume mismatch")
    report={"status":"REFERENCE_ENVELOPE_ONLY","units":"mm","bounds_mm":[W,D,H],"solid_count":1,
            "volume_mm3":solids[0].Volume(),"step_sha256":sha256(step),"native_fcstd":"NOT_GENERATED"}
    (OUT/"AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    return report

def _verified_file(record,base,label):
    if not isinstance(record,dict) or not record.get("file") or not record.get("sha256"):
        raise GateError(f"{label}: evidence requires file and sha256")
    root=base.resolve()
    path=(base/record["file"]).resolve()
    if not path.is_relative_to(root): raise GateError(f"{label}: evidence path escapes manifest directory")
    if not path.is_file(): raise GateError(f"{label}: evidence file missing")
    if sha256(path).lower()!=str(record["sha256"]).lower(): raise GateError(f"{label}: SHA-256 mismatch")
    return path

def validate_component(item,base):
    if not isinstance(item,dict): raise GateError("component record must be an object")
    if item.get("release_status")!="APPROVED_FOR_CAD_ASSEMBLY":
        raise GateError(f"{item.get('id','unnamed')}: not approved for CAD assembly")
    coo=str(item.get("country_of_origin","")).strip().lower()
    control=str(item.get("manufacturer_control_country","")).strip().lower()
    prohibited={"china","prc","cn","people's republic of china"}
    unresolved={"","unknown","unverified","tbd","n/a","na","not available","not verified"}
    if coo in prohibited: raise GateError(f"{item.get('id','unnamed')}: China-origin component prohibited")
    if control in prohibited: raise GateError(f"{item.get('id','unnamed')}: China-controlled manufacturer prohibited")
    if coo in unresolved: raise GateError(f"{item.get('id','unnamed')}: COO unresolved")
    if control in unresolved: raise GateError(f"{item.get('id','unnamed')}: manufacturer control country unresolved")
    required=("id","manufacturer","mpn","country_of_origin","manufacturer_control_country",
              "coo_verified","ownership_control_verified","step_file","step_sha256",
              "datasheet","datasheet_sha256","origin_evidence","release_status","transform_mm_deg")
    missing=[k for k in required if k not in item or item[k] is None or item[k]==""]
    if missing: raise GateError(f"{item.get('id','unnamed')}: missing {', '.join(missing)}")
    if item["coo_verified"] is not True: raise GateError(f"{item['id']}: COO not verified")
    if item["ownership_control_verified"] is not True: raise GateError(f"{item['id']}: ownership/control not verified")
    if not isinstance(item["origin_evidence"],list) or not item["origin_evidence"]:
        raise GateError(f"{item['id']}: COO origin evidence missing")
    for evidence in item["origin_evidence"]: _verified_file(evidence,base,f"{item['id']} origin evidence")
    _verified_file({"file":item["datasheet"],"sha256":item["datasheet_sha256"]},base,f"{item['id']} datasheet")
    step_path=(base/item["step_file"]).resolve()
    if not step_path.is_relative_to(base.resolve()): raise GateError(f"{item['id']}: STEP path escapes manifest directory")
    if not step_path.is_file(): raise GateError(f"{item['id']}: STEP file missing")
    if sha256(step_path).lower()!=str(item["step_sha256"]).lower(): raise GateError(f"{item['id']}: STEP SHA-256 mismatch")
    tr=item["transform_mm_deg"]
    if not isinstance(tr,dict) or set(tr)!={"x","y","z","rx","ry","rz"}:
        raise GateError(f"{item['id']}: invalid transform keys")
    raw=[tr[k] for k in ("x","y","z","rx","ry","rz")]
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for v in raw):
        raise GateError(f"{item['id']}: transform values must be finite numbers")
    v=[float(x) for x in raw]
    solids=importers.importStep(str(step_path)).solids().vals()
    if not solids or any(not s.isValid() for s in solids): raise GateError(f"{item['id']}: invalid STEP solids")
    loc=cq.Location(cq.Vector(v[0],v[1],v[2]),cq.Vector(1,0,0),v[3])
    loc=loc*cq.Location(cq.Vector(0,0,0),cq.Vector(0,1,0),v[4])
    loc=loc*cq.Location(cq.Vector(0,0,0),cq.Vector(0,0,1),v[5])
    return step_path,cq.Compound.makeCompound(solids),loc

def build_assembly(manifest_path):
    if not manifest_path.exists(): manifest_path.write_text(json.dumps(TEMPLATE,indent=2)+"\n")
    manifest=json.loads(manifest_path.read_text())
    if manifest.get("schema_version")!=1 or not isinstance(manifest.get("components"),list): raise GateError("Invalid assembly manifest schema")
    a=cq.Assembly(name="PUI89_AI_HOME_REV_X1_EVIDENCE_GATED_ASSEMBLY")
    a.add(cq.Workplane("XY").box(W,D,H,centered=(True,True,False)).val(),name="OWNER_TARGET_ENVELOPE_REFERENCE_ONLY")
    records=[]
    for item in manifest["components"]:
        f,shape,loc=validate_component(item,manifest_path.parent)
        placed=shape.moved(loc); bb=placed.BoundingBox()
        if bb.xmin < -W/2 or bb.xmax > W/2 or bb.ymin < -D/2 or bb.ymax > D/2 or bb.zmin < 0 or bb.zmax > H:
            raise GateError(f"{item['id']}: component exceeds owner target envelope")
        a.add(shape,name=item["id"],loc=loc)
        records.append({"id":item["id"],"manufacturer":item["manufacturer"],"mpn":item["mpn"],
                        "country_of_origin":item["country_of_origin"],"step_sha256":sha256(f),
                        "bbox_mm":[bb.xmin,bb.ymin,bb.zmin,bb.xmax,bb.ymax,bb.zmax],
                        "datasheet":item["datasheet"],"origin_evidence":item["origin_evidence"]})
    path=OUT/"AI_HOME_REV_X1_EVIDENCE_GATED_ASSEMBLY.step"
    a.save(str(path),exportType="STEP")
    imported=importers.importStep(str(path)); solids=imported.solids().vals()
    if not solids or any(not s.isValid() for s in solids): raise GateError("Assembly STEP round-trip invalid")
    bb=imported.val().BoundingBox()
    report={"status":"ASSEMBLY_STEP_GENERATED_WITH_VERIFIED_COMPONENTS" if records else "ENVELOPE_ONLY_NO_COMPONENTS",
            "release":HOLD,"units":"mm","actual_component_count":len(records),"components":records,
            "step":{"sha256":sha256(path),"solid_count":len(solids),"bbox_mm":[bb.xlen,bb.ylen,bb.zlen]},
            "native_freecad_fcstd":"NOT_GENERATED_BY_CADQUERY",
            "not_verified":["collision/interference","tolerance stack","mass/CoG","structural/thermal/electrical safety","physical validation","manufacturing release"]}
    (OUT/"AI_HOME_REV_X1_ASSEMBLY_VALIDATION_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    return report

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,default=ROOT/"assembly_manifest.json")
    args=p.parse_args()
    try:
        env=build_reference_envelope(); assembly=build_assembly(args.manifest)
    except (GateError,OSError,json.JSONDecodeError) as e:
        print(json.dumps({"status":"BLOCKED","release":HOLD,"reason":str(e)},indent=2)); return 2
    print(json.dumps({"envelope":env,"assembly":assembly},indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
