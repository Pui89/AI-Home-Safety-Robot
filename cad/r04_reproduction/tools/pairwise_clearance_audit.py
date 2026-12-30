from __future__ import annotations
import itertools, json
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
PART_DIR = ROOT / 'cad' / 'parts'
OUT = ROOT / 'reports' / 'AI_HOME_GLOBAL_PAIRWISE_CLEARANCE_AUDIT.json'
MIN_CLEARANCE_MM = 3.0
VOLUME_TOL_MM3 = 1e-3
INTENDED_CONTACTS = {
    frozenset(('01_structural_chassis.step','02_lower_tray.step')),
    frozenset(('02_lower_tray.step','03_battery_envelope_REFERENCE.step')),
    frozenset(('05_body_shell.step','06_top_cover.step')),
    frozenset(('06_top_cover.step','08_estop_reference.step')),
}

files = sorted(PART_DIR.glob('*.step'))
if len(files) != 20:
    raise SystemExit(f'Expected 20 STEP parts; found {len(files)}')
parts = [(p.name, cq.importers.importStep(str(p)).val()) for p in files]
pairs = []
for (na, a), (nb, b) in itertools.combinations(parts, 2):
    overlap = a.intersect(b).Volume()
    distance = a.distance(b)
    intended = frozenset((na, nb)) in INTENDED_CONTACTS
    if overlap > VOLUME_TOL_MM3:
        status = 'COLLISION_FAIL'
    elif intended and distance <= 0.01:
        status = 'PASS_INTENDED_CONTACT'
    elif distance + 1e-6 < MIN_CLEARANCE_MM:
        status = 'CLEARANCE_FAIL'
    else:
        status = 'PASS_CLEARANCE'
    pairs.append({'part_a':na,'part_b':nb,'intersection_volume_mm3':round(overlap,6),
                  'minimum_surface_distance_mm':round(distance,3),
                  'interface':'INTENDED_CONTACT' if intended else 'NONE','status':status})
collisions = [p for p in pairs if p['status']=='COLLISION_FAIL']
fails = [p for p in pairs if p['status']=='CLEARANCE_FAIL']
contacts = [p for p in pairs if p['status']=='PASS_INTENDED_CONTACT']
noncontact = [p for p in pairs if p['interface']=='NONE']
minimum = min((p['minimum_surface_distance_mm'] for p in noncontact),default=None)
compound = cq.Compound.makeCompound([s for _,s in parts])
bb = compound.BoundingBox()
bbox = [round(bb.xlen,3),round(bb.ylen,3),round(bb.zlen,3)]
target = [270.0,320.0,304.0]
report = {
 'scope':'Static B-rep pairwise intersection and minimum surface-distance audit',
 'cad_engine':f'CadQuery {cq.__version__} / OpenCascade','units':'mm',
 'part_count':len(parts),'pair_count':len(pairs),
 'minimum_noncontact_clearance_mm':minimum,'required_noncontact_clearance_mm':MIN_CLEARANCE_MM,
 'intended_contact_pairs':len(contacts),'collision_pairs':len(collisions),
 'clearance_fail_pairs':len(fails),'bbox_actual_mm':bbox,'bbox_target_mm':target,
 'bbox_delta_mm':[round(bbox[i]-target[i],3) for i in range(3)],
 'envelope_status':'PASS' if bbox==target else 'FAIL',
 'pairwise_status':'PASS' if not collisions and not fails and bbox==target else 'FAIL_HOLD',
 'limitations':['Static geometry only; moving wheel/suspension swept volumes, cables, fasteners, seals, tolerance stacks and deformation are not included.',
 'Four declared zero-gap pairs are mating/seating interfaces; joint and fastener design remains unverified.',
 'Motor, battery, compute and sensor solids are reference envelopes, not selected hardware.',
 'No traction, slip, braking, slope, obstacle, tip-over, ingress, impact, fatigue or environmental test is represented.',
 'The 3 mm clearance is a preliminary screening criterion, not a universal manufacturing tolerance.'],
 'collisions':collisions,'clearance_failures':fails,'pair_results':pairs
}
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps(report,indent=2)+'\\n')
print(json.dumps({k:report[k] for k in ['part_count','pair_count','minimum_noncontact_clearance_mm','required_noncontact_clearance_mm','intended_contact_pairs','collision_pairs','clearance_fail_pairs','bbox_actual_mm','bbox_delta_mm','pairwise_status']},indent=2))
if report['pairwise_status']!='PASS':
    raise SystemExit('FAIL_HOLD: collision, clearance or envelope gate failed')
