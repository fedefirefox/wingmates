"""Background smoke test. blender -b --factory-startup --disable-autoexec -t 1 --python-exit-code 1 -P tools/test_blender.py"""
from pathlib import Path
import runpy
import bpy

if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError('Use a clean background session')
root = Path(__file__).resolve().parents[1] / 'plugins/wingmates/skills'
report = runpy.run_path(str(root/'blender-export/scripts/mesh_report.py'))['report']
obj = bpy.data.objects['Cube']
base = report(['Cube'])['levels'][0]
assert base['tris'] == 12 and base['uv'] == 1 and base['cm'] == [200.0]*3
assert base['used'] == [0] and base['slots']
obj.scale = (2, 1, .5)
bpy.context.scene.unit_settings.scale_length = .01
bpy.context.view_layer.update()
scaled = report(['Cube'])['levels'][0]
assert all(abs(a-b) < .0001 for a,b in zip(scaled['cm'], [4, 2, 1]))
obj.modifiers.new('Subdivision', 'SUBSURF')
bpy.context.view_layer.update()
assert report(['Cube'])['levels'][0]['tris'] > 12
assert len(obj.data.polygons) == 6
print('Blender mesh report passed on factory cube, world scale, scene units and evaluated modifier.')

from tempfile import TemporaryDirectory

render = runpy.run_path(str(root/'blender-export/scripts/pose_sheet.py'))['render']
obj.modifiers.clear()
obj.keyframe_insert('scale', frame=1)
obj.scale.x = 3
obj.keyframe_insert('scale', frame=4)
bpy.context.scene.frame_set(2, subframe=.25)

def snapshot():
    return (bpy.context.scene.frame_current_final, len(bpy.data.scenes), len(bpy.data.objects),
            len(bpy.data.cameras), len(bpy.data.meshes))

before = snapshot()
with TemporaryDirectory() as d:
    dst = Path(d)/'test.png'
    size = render('Cube', dst, [1, 4, 1], tile=128)
    assert abs(size-6*1.12)<.001, size
    assert snapshot()==before
    image = bpy.data.images.load(str(dst))
    assert tuple(image.size)==(384,256)
    pixels = list(image.pixels)[::4]
    assert max(pixels)-min(pixels)>.08
    def difference(row, col):
        return sum(abs(pixels[i]-pixels[i+col*128]) for y in range(row*128,(row+1)*128)
                   for i in range(384*y,384*y+128))
    assert difference(1,1)>difference(1,2)+10
    bpy.data.images.remove(image)
    try:
        render('Cube', dst, [1])
    except FileExistsError:
        pass
    else:
        raise AssertionError('Overwrote an earlier study')
print('Pose sheet passed for scale, timing, different poses, cleanup and overwrite protection.')

import numpy as np

bridge = runpy.run_path(str(root/'blender-export/scripts/mesh_bridge.py'))
with TemporaryDirectory() as d:
    src = Path(d)/'layers.npz'
    obj.location = (2, -3, 1)
    obj.rotation_euler.z = .8
    bpy.context.view_layer.update()
    original = bridge['points'](obj)
    bridge['export_layers'](src, obj, obj, obj, np.ones(len(original)))
    with np.load(src, allow_pickle=False) as data:
        assert np.allclose(data['rest'], original)
        dst = Path(d)/'moved.npy'
        np.save(dst, data['detail'] + (0, 0, 3))
    copy = bridge['preview'](obj, dst)
    bpy.context.view_layer.update()
    assert copy.data != obj.data
    assert np.allclose(bridge['points'](copy), original + (0, 0, 3))
    assert np.allclose(bridge['points'](obj), original)
print('Numeric bridge preserves rotation, scale, translation and original mesh.')

sample = runpy.run_path(str(root/'flight/scripts/blender_trace.py'))['sample']
motion = runpy.run_path(str(root/'flight/scripts/wing_motion.py'))
bpy.ops.object.armature_add(enter_editmode=True)
rig = bpy.context.object
base = rig.data.edit_bones[0]
base.name = 'Chest'
for name, x in [('Left', -2), ('Right', 2)]:
    bone = rig.data.edit_bones.new(name)
    bone.head, bone.tail, bone.parent = (0,0,1), (x,0,1), base
bpy.ops.object.mode_set(mode='OBJECT')
chest = rig.pose.bones['Chest']
chest.rotation_mode = 'XYZ'
for frame, yaw in [(1,0), (3,1.2)]:
    chest.rotation_euler.z = yaw
    chest.location.x = frame
    chest.keyframe_insert('rotation_euler',frame=frame)
    chest.keyframe_insert('location',frame=frame)
before = snapshot()
with TemporaryDirectory() as d:
    p = Path(d)/'trace.csv'
    sample(rig.name,'Chest','Left','Right',1,3,p)
    rows = list(motion['read'](p))
    assert len(rows)==3 and np.allclose([r[1:] for r in rows],[-2,0,1,2,0,1],atol=1e-5),rows
    assert rows[0][0]==0 and rows[-1][0]>0 and snapshot()==before
print('Blender trace passed translation and rotation cancellation and CSV readback.')
