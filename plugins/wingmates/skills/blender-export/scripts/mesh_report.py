"""Blender Python. Select a static base mesh and its LODs in order via names.
blender -b prop.blend --python-exit-code 1 -P mesh_report.py -- Prop Prop_LOD1
Capture the JSON line after WM_MESH. No scene or file changes.
"""
import json
import sys


def describe(obj, depsgraph, cm_per_unit):
    if obj.type != 'MESH':
        raise ValueError('Expected a static mesh')
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    try:
        mesh.calc_loop_triangles()
        if not mesh.loop_triangles:
            raise ValueError('Empty mesh')
        points = [evaluated.matrix_world @ v.co for v in mesh.vertices]
        bounds = [(max(p[i] for p in points) - min(p[i] for p in points)) * cm_per_unit
                  for i in range(3)]
        slots = [s.material.name if s.material else '' for s in evaluated.material_slots]
        return dict(name=obj.name, cm=bounds, tris=len(mesh.loop_triangles),
                    uv=len(mesh.uv_layers), slots=slots,
                    used=sorted({f.material_index for f in mesh.polygons}))
    finally:
        evaluated.to_mesh_clear()


def report(names):
    import bpy
    if not names or len(set(names)) != len(names):
        raise ValueError('Supply distinct mesh names in decreasing detail order')
    scene = bpy.context.scene
    scale = 100.0 * scene.unit_settings.scale_length
    dg = bpy.context.evaluated_depsgraph_get()
    return {'levels': [describe(scene.objects[name], dg, scale) for name in names]}


if __name__ == '__main__':
    if '--' not in sys.argv:
        raise SystemExit('Use -- BaseName [LOD1Name ...]')
    print('WM_MESH ' + json.dumps(report(sys.argv[sys.argv.index('--') + 1:]), allow_nan=False))
