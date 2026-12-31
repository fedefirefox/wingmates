"""Transfer world-space base mesh positions between Blender and a numeric tool.

Use the functions from a trusted Blender Python console. No file is saved automatically.
Base vertices only. No armature evaluation, modifiers, shape keys or material exports.
"""
from pathlib import Path
import bpy
import numpy as np


def points(obj):
    if obj.type != 'MESH' or obj.mode != 'OBJECT' or not obj.data.vertices:
        raise ValueError('Select a nonempty mesh in Object Mode')
    world = np.asarray(obj.matrix_world, dtype=float)
    xyz = np.empty(len(obj.data.vertices)*3, dtype=np.float32)
    obj.data.vertices.foreach_get('co', xyz)
    return xyz.reshape(-1, 3) @ world[:3, :3].T + world[:3, 3]


def export_layers(path, body, changed, detail, influence):
    """Write a follow_skin input. Check vertex correspondence in the source file first."""
    rest, sculpt, layer = points(body), points(changed), points(detail)
    mask = np.asarray(influence, dtype=float)
    if rest.shape != sculpt.shape or mask.shape != (len(layer),):
        raise ValueError('Check body topology and one influence per detail vertex')
    if not np.isfinite(mask).all() or np.any((mask < 0) | (mask > 1)):
        raise ValueError('Use finite weights in [0,1]')
    with Path(path).open('xb') as f:
        np.savez(f, rest=rest, sculpt=sculpt, detail=layer, influence=mask)


def preview(obj, path):
    """Link a new independent base mesh. Work on the same vertex order as the export."""
    if obj.data.shape_keys:
        raise ValueError('Use a static duplicate without shape keys')
    world = points(obj)
    moved = np.load(path, allow_pickle=False)
    if not isinstance(moved, np.ndarray) or moved.shape != world.shape or moved.dtype.kind not in 'fiu':
        raise ValueError('Expected one real XYZ vector per vertex in a numeric NPY')
    transform = np.linalg.inv(np.asarray(obj.matrix_world, dtype=float))
    local = (moved @ transform[:3, :3].T + transform[:3, 3]).astype(np.float32)
    if not np.isfinite(local).all():
        raise ValueError('Check transform and coordinates')
    mesh = obj.data.copy()
    mesh.vertices.foreach_set('co', local.ravel())
    mesh.update()
    result = bpy.data.objects.new(obj.name+' Study', mesh)
    result.matrix_world = obj.matrix_world.copy()
    bpy.context.scene.collection.objects.link(result)
    return result
