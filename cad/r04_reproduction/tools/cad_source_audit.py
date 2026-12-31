from __future__ import annotations
import hashlib, json
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
PART_DIR = ROOT / 'cad' / 'parts'
ASSEMBLY = ROOT / 'cad' / 'step' / 'PUI89_AI_HOME_MASTER_COMPOUND_R04.step'
SOURCE = ROOT / 'build_ai_home_r04.py'
TARGET = [270.0, 320.0, 304.0]

def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def inspect_step(path):
    shape = cq.importers.importStep(str(path)).val()
    solids = shape.Solids()
    invalid = sum(not solid.isValid() for solid in solids)
    bb = shape.BoundingBox()
    return {'file': str(path.relative_to(ROOT)), 'bytes': path.stat().st_size,
            'sha256': sha256(path), 'readback': 'PASS', 'solid_count': len(solids),
            'invalid_solids': invalid,
            'bbox_mm': [round(bb.xlen, 3), round(bb.ylen, 3), round(bb.zlen, 3)],
            'validity': 'PASS' if invalid == 0 else 'FAIL'}

parts = sorted(PART_DIR.glob('*.step'))
if len(parts) != 20:
    raise SystemExit('Expected 20 individual STEP files; found %d' % len(parts))
part_results = [inspect_step(path) for path in parts]
assembly = inspect_step(ASSEMBLY)
if assembly['solid_count'] != 20 or assembly['invalid_solids'] != 0:
    raise SystemExit('Master STEP failed solid validity/count gate')
actual = assembly['bbox_mm']
delta = [round(actual[i] - TARGET[i], 3) for i in range(3)]
exact_match = actual == TARGET
report = {
    'package': 'PUI89 AI HOME dimension-reconciled CAD source',
    'revision_identity': 'R04-derived geometry updated to provisional Rev X1 outer envelope; not design freeze',
    'units': 'mm', 'cad_engine': 'CadQuery %s / OpenCascade' % cq.__version__,
    'source_file': SOURCE.name, 'source_sha256': sha256(SOURCE),
    'source_execution': 'PASS', 'individual_part_step_exports': len(parts),
    'individual_part_readbacks': part_results, 'master_compound_step': assembly,
    'actual_bbox_mm': actual, 'rev_x1_target_mm': TARGET,
    'source_minus_target_mm': delta,
    'envelope_reconciliation': 'PASS' if exact_match else 'FAIL_HOLD',
    'dimension_changes': {'outer_bumper_envelope': '270 x 320 mm',
        'body_shell_height': '190 -> 164 mm', 'top_cover_z_range': '284..292 mm',
        'estop_z_range': '292..304 mm',
        'note': 'Envelope correction only; internal fit, clearances, collision, strength and ergonomics remain unverified.'},
    'historical_3_13mm_discrepancy': {'status': 'UNRESOLVED',
        'reason': 'Original comparison artifact and measurement datum/axis are unavailable; this geometry change does not explain that historical value.'},
    'freecad_native': {'status': 'NOT_GENERATED',
        'reason': 'FreeCAD runtime unavailable; STEP-derived FCStd macro has not been executed.'},
    'mass_cg': 'NOT_VERIFIED', 'fea': 'NOT_RUN', 'interference': 'NOT_RUN',
    'hardware_selection': 'NOT_VERIFIED', 'manufacturing_release': 'NOT_APPROVED'
}
(ROOT / 'reports').mkdir(exist_ok=True)
(ROOT / 'reports' / 'R04_SOURCE_REPRODUCIBILITY_QA.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k: report[k] for k in ['source_execution','individual_part_step_exports','master_compound_step','actual_bbox_mm','rev_x1_target_mm','source_minus_target_mm','envelope_reconciliation']}, indent=2))
if not exact_match:
    raise SystemExit('FAIL_HOLD: exact target envelope mismatch')
