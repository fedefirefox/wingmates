"""Compare matching Blender and Unreal world-space samples after an axis conversion.
python compare_rig.py reference.json sampled.json --flip y --tolerance-cm 0.5
Each report maps pose IDs to bone names to [x,y,z] in centimetres.
Use stable names such as walk_013 for matched frames. Omit --flip for identical bases.
"""
import argparse
import json
import math
from pathlib import Path


def pose(points):
    result = {}
    for bone, xyz in points.items():
        key = bone.casefold()
        if (not key or key in result or len(xyz) != 3 or
                any(not math.isfinite(x) for x in xyz)):
            raise ValueError('Expected distinct names and finite positions')
        result[key] = xyz
    return result


def compare(reference, sampled, flip=None):
    if not reference or reference.keys() != sampled.keys():
        raise ValueError('Missing or unexpected pose')
    worst = None
    total = 0
    for name in reference:
        a, b = pose(reference[name]), pose(sampled[name])
        if not a or a.keys() != b.keys():
            raise ValueError('Missing or unexpected bone in ' + name)
        for key, xyz in a.items():
            expected = [-v if axis == flip else v for axis, v in zip('xyz', xyz)]
            distance = math.dist(expected, b[key])
            total += 1
            if worst is None or distance > worst['error_cm']:
                worst = dict(error_cm=distance, pose=name, bone=key)
    return dict(samples=total, worst=worst)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference', type=Path)
    p.add_argument('sampled', type=Path)
    p.add_argument('--flip', choices=['x', 'y', 'z'])
    p.add_argument('--tolerance-cm', type=float, required=True)
    args = p.parse_args()
    if not math.isfinite(args.tolerance_cm) or args.tolerance_cm < 0:
        p.error('Provide a nonnegative finite tolerance')
    result = compare(json.loads(args.reference.read_text(encoding='utf-8-sig')),
                     json.loads(args.sampled.read_text(encoding='utf-8-sig')), args.flip)
    print(json.dumps(result))
    if result['worst']['error_cm'] > args.tolerance_cm:
        raise SystemExit('Rig position drift exceeds tolerance')
