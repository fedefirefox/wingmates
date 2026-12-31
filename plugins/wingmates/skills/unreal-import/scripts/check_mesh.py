"""Compare a Blender mesh report with a saved Unreal static mesh report.
python check_mesh.py source.json engine.json --hulls 1
In the Unreal Python console use runpy.run_path('check_mesh.py')['capture']('/Game/Props/SM_Box').
Print json.dumps(result) and save just that object locally. This script does not import or save assets.
"""
import argparse
import json
import math
from pathlib import Path


def capture(path):
    import unreal as ue
    api = ue.get_editor_subsystem(ue.StaticMeshEditorSubsystem) or ue.get_default_object(ue.StaticMeshEditorSubsystem)
    mesh = ue.load_asset(path)
    if not isinstance(mesh, ue.StaticMesh):
        raise ValueError('Expected a static mesh')
    n = api.get_lod_count(mesh)
    box = mesh.get_bounding_box()
    slots = mesh.get_editor_property('static_materials')
    return dict(cm=[getattr(box.max, k) - getattr(box.min, k) for k in 'xyz'],
                tris=[mesh.get_num_triangles(i) for i in range(n)],
                slots=[str(x.get_editor_property('material_slot_name')) for x in slots],
                assigned=[bool(mesh.get_material(i)) for i in range(len(slots))],
                screens=list(api.get_lod_screen_sizes(mesh))[:n],
                hulls=api.get_convex_collision_count(mesh))


def check(source, actual, hulls, tolerance_cm=0.2):
    """Static, UV-mapped, strictly decreasing authored LODs. Axis swaps are allowed."""
    levels = source['levels']
    if not levels or not math.isfinite(tolerance_cm) or tolerance_cm < 0 or hulls < 0:
        raise ValueError('Check levels, tolerance and expected hull count')
    base = levels[0]
    failures = []
    for i, row in enumerate(levels):
        if row['tris'] <= 0 or (i and row['tris'] >= levels[i-1]['tris']):
            failures.append(f'LOD {i} is empty or not reduced')
        if (not row['uv'] or row['uv'] != base['uv'] or row['slots'] != base['slots']
                or row['used'] != base['used']):
            failures.append(f'LOD {i} lost UVs or material assignments')
    a, b = sorted(base['cm']), sorted(actual['cm'])
    if len(a) != 3 or len(b) != 3 or not all(
            math.isfinite(x) and math.isfinite(y) and x >= 0 and y >= 0 and abs(x-y) <= tolerance_cm
            for x, y in zip(a, b)):
        failures.append('Base bounds differ in centimetres')
    if actual['tris'] != [r['tris'] for r in levels]:
        failures.append('Triangle counts or LOD count differ')
    if not base['slots'] or not all(base['slots']) or actual['slots'] != base['slots']:
        failures.append('Material slot names or order changed')
    if 'assigned' in actual and actual['assigned'] != [True] * len(base['slots']):
        failures.append('Unbound material')
    if actual['hulls'] != hulls:
        failures.append('Unexpected convex hull count')
    s = actual['screens']
    if (len(s) != len(levels) or any(not math.isfinite(v) or v <= 0 for v in s)
            or any(a <= b for a, b in zip(s, s[1:]))):
        failures.append('Missing or unordered screen thresholds')
    return failures


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('engine', type=Path)
    parser.add_argument('--hulls', type=int, required=True)
    parser.add_argument('--tolerance-cm', type=float, default=.2)
    args = parser.parse_args()
    src, ue = (json.loads(p.read_text(encoding='utf-8-sig')) for p in (args.source, args.engine))
    errors = check(src, ue, args.hulls, args.tolerance_cm)
    if errors:
        raise SystemExit('\n'.join(errors))
    if 'assigned' not in ue:
        print('Material bindings not recorded. Check them in the editor.')
    print('Reported mesh fields match. Inspect axes, materials, collisions and LOD switches in play.')
