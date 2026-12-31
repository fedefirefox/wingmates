"""Blender background helper. Render two views of the evaluated mesh at fixed scale.

blender -b --disable-autoexec trusted.blend -t 1 --python-exit-code 1 -P pose_sheet.py -- Body study.png 1 9 17
Use a trusted, in-place action on a single mesh. Columns follow the given frames.
Top row looks from -Y, bottom from +X. The output uses neutral Workbench light.
"""
from pathlib import Path
import argparse
from math import isfinite, pi
import sys

import bpy
from mathutils import Matrix, Vector


def render(name, destination, frames, tile=384):
    path = Path(destination).resolve()
    if not bpy.app.background or path.suffix.lower() != '.png':
        raise ValueError('Run in background with a new PNG path')
    if not 1 <= len(frames) <= 8 or not 64 <= tile <= 1024:
        raise ValueError('Choose 1 to 8 frames and a tile size of 64 to 1024')
    if not path.parent.is_dir() or path.exists():
        raise FileExistsError('Select a new file in an existing directory')
    source = bpy.context.scene
    obj = bpy.context.view_layer.objects.get(name)
    if obj is None or obj.type != 'MESH':
        raise ValueError('Choose a visible mesh in the active view layer')
    saved = source.frame_current, source.frame_subframe
    scene = bpy.data.scenes.new('Pose study')
    meshes, copies, points = [], [], []
    camera = None
    try:
        for frame in frames:
            source.frame_set(frame)
            graph = bpy.context.evaluated_depsgraph_get()
            current = obj.evaluated_get(graph)
            mesh = bpy.data.meshes.new_from_object(current, depsgraph=graph)
            meshes.append(mesh)
            if not mesh.polygons:
                raise ValueError('No visible faces at frame '+str(frame))
            mesh.transform(current.matrix_world)
            mesh.update()
            for row, angle in enumerate((0, -pi/2)):
                copy = bpy.data.objects.new('Study', mesh)
                copies.append(copy)
                scene.collection.objects.link(copy)
                copy.rotation_euler.z = angle
                if not row:
                    points.extend(Vector(p) for p in copy.bound_box)
        low = Vector(tuple(min(p[k] for p in points) for k in range(3)))
        high = Vector(tuple(max(p[k] for p in points) for k in range(3)))
        pivot = (low+high)/2
        size = max(high-low)*1.12
        if not isfinite(size) or size <= 0:
            raise ValueError('Invalid geometry bounds')
        for i, copy in enumerate(copies):
            col, row = divmod(i, 2)
            center = Vector(((col-(len(frames)-1)/2)*size, 0, (.5-row)*size))
            copy.location = center - Matrix.Rotation(-row*pi/2, 3, 'Z') @ pivot
        camera = bpy.data.cameras.new('Study camera')
        eye = bpy.data.objects.new('Study camera', camera)
        copies.append(eye)
        scene.collection.objects.link(eye)
        eye.location = (0, -size*3, 0)
        eye.rotation_euler.x = pi/2
        camera.type = 'ORTHO'
        camera.ortho_scale = size*max(len(frames), 2)
        camera.clip_end = 6*size
        camera.clip_start = .01*size
        scene.camera = eye
        scene.render.engine = 'BLENDER_WORKBENCH'
        scene.render.resolution_x = len(frames)*tile
        scene.render.resolution_y = tile*2
        scene.render.resolution_percentage = 100
        scene.render.image_settings.file_format = 'PNG'
        scene.render.use_overwrite = False
        scene.render.filepath = str(path)
        shading = scene.display.shading
        shading.light = 'STUDIO'
        shading.color_type = 'SINGLE'
        shading.single_color = (.62, .66, .74)
        shading.show_cavity = True
        scene.display.render_aa = '8'
        status = bpy.ops.render.render(scene=scene.name, write_still=True)
        if 'FINISHED' not in status or not path.is_file():
            raise RuntimeError('Workbench render failed')
        return size
    finally:
        source.frame_set(saved[0], subframe=saved[1])
        for copy in copies:
            bpy.data.objects.remove(copy, do_unlink=True)
        if camera is not None:
            bpy.data.cameras.remove(camera)
        for mesh in meshes:
            bpy.data.meshes.remove(mesh)
        bpy.data.scenes.remove(scene)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mesh')
    parser.add_argument('output')
    parser.add_argument('frames', type=int, nargs='+')
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    print('World units per tile', render(args.mesh, args.output, args.frames))
