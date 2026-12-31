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
