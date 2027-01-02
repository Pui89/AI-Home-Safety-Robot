"""Fail-closed local permitted-zone polygon configuration validator."""
import math

def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False

def _orient(a,b,c):
    value=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return value if math.isfinite(value) else None
def _intersects(a,b,c,d):
    values=(_orient(a,b,c),_orient(a,b,d),_orient(c,d,a),_orient(c,d,b))
    if any(value is None for value in values): return None
    o1,o2,o3,o4=values
    return ((o1>0 and o2<0 or o1<0 and o2>0) and (o3>0 and o4<0 or o3<0 and o4>0))
def validate_zone_configuration(config):
    denied={"localization_authority":False,"movement_authority":False}
    if not isinstance(config,dict) or set(config)!={"map_id","floor_id","coordinate_unit","zones","evidence_ref"}:
        return {"state":"HOLD","reasons":["map_configuration_schema_invalid"],**denied}
    if any(not isinstance(config[k],str) or not config[k].strip() for k in ("map_id","floor_id","evidence_ref")) or config["coordinate_unit"]!="mm":
        return {"state":"HOLD","reasons":["map_identity_unit_or_evidence_invalid"],**denied}
    zones=config["zones"]
    if not isinstance(zones,list) or not zones:
        return {"state":"HOLD","reasons":["zone_list_missing"],**denied}
    ids=set(); allowed=0
    for z in zones:
        if not isinstance(z,dict) or set(z)!={"zone_id","mode","polygon_mm","evidence_ref"}:
            return {"state":"HOLD","reasons":["zone_schema_invalid"],**denied}
        zid=z["zone_id"]
        if not isinstance(zid,str) or not zid.strip() or zid in ids:
            return {"state":"HOLD","reasons":["zone_id_missing_or_duplicate"],**denied}
        ids.add(zid)
        if z["mode"] not in {"ALLOWED","BLOCKED"} or not isinstance(z["evidence_ref"],str) or not z["evidence_ref"].strip():
            return {"state":"HOLD","reasons":["zone_mode_or_evidence_invalid"],**denied}
        allowed += z["mode"]=="ALLOWED"
        poly=z["polygon_mm"]
        if not isinstance(poly,list) or len(poly)<3:
            return {"state":"HOLD","reasons":["polygon_too_few_vertices"],**denied}
        pts=[]
        for p in poly:
            if not isinstance(p,(list,tuple)) or len(p)!=2 or any(isinstance(v,bool) or not isinstance(v,(int,float)) or not _finite_number(v) for v in p):
                return {"state":"HOLD","reasons":["polygon_coordinate_invalid"],**denied}
            pts.append((float(p[0]),float(p[1])))
        if len(set(pts))<3:
            return {"state":"HOLD","reasons":["polygon_degenerate"],**denied}
        try:
            area_terms=[pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts))]
            twice_area=math.fsum(area_terms)
        except (OverflowError,ValueError):
            return {"state":"HOLD","reasons":["polygon_geometry_out_of_numeric_range"],**denied}
        if not all(math.isfinite(v) for v in area_terms) or not math.isfinite(twice_area):
            return {"state":"HOLD","reasons":["polygon_geometry_out_of_numeric_range"],**denied}
        if abs(twice_area)<1e-9:
            return {"state":"HOLD","reasons":["polygon_degenerate"],**denied}
        n=len(pts)
        for i in range(n):
            for j in range(i+1,n):
                if j in {i,(i+1)%n} or i in {j,(j+1)%n}: continue
                if i==0 and j==n-1: continue
                intersection=_intersects(pts[i],pts[(i+1)%n],pts[j],pts[(j+1)%n])
                if intersection is None:
                    return {"state":"HOLD","reasons":["polygon_geometry_out_of_numeric_range"],**denied}
                if intersection:
                    return {"state":"HOLD","reasons":["polygon_self_intersection"],**denied}
    if allowed==0:
        return {"state":"HOLD","reasons":["no_allowed_zone_defined"],**denied}
    return {"state":"ZONE_CONFIG_VALID_LOCALIZATION_NOT_VERIFIED","map_id":config["map_id"],
            "floor_id":config["floor_id"],"zone_count":len(zones),
            "reasons":["configuration_only_no_pose_or_movement_validation"],**denied}
