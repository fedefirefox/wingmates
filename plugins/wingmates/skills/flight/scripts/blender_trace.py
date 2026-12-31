"""Blender to wing_motion.py. Sample evaluated bone tails in chest-relative rest axes.

blender -b --disable-autoexec trusted.blend -t 1 --python-exit-code 1 -P blender_trace.py -- Rig Spine Left Right 1 96 take.csv
Use a Z-up rest rig, one continuous action and distinct landmark bones. Distances
are in armature data units, excluding object scale. Chest scale is not removed.
"""
import argparse
import csv
from pathlib import Path
import sys
import bpy


def sample(rig, chest, left, right, first, last, path):
    scene = bpy.context.scene
    obj = bpy.context.view_layer.objects.get(rig)
    if not obj or obj.type != 'ARMATURE' or obj.mode == 'EDIT':
        raise ValueError('Select an armature outside Edit Mode')
    names = {chest, left, right}
    if len(names) != 3 or any(name not in obj.data.bones for name in names) or first >= last:
        raise ValueError('Check three distinct bone names and increasing frames')
    saved = scene.frame_current, scene.frame_subframe
    step = scene.render.fps_base/scene.render.fps
    rest = obj.data.bones[chest].matrix_local.to_quaternion()
    try:
        with Path(path).open('x', encoding='utf8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(('seconds','lx','ly','lz','rx','ry','rz'))
            for frame in range(first, last+1):
                scene.frame_set(frame)
                pose = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).pose.bones
                base = pose[chest]
                relative = rest @ base.matrix.to_quaternion().inverted()
                tips = [relative @ (pose[key].tail-base.head) for key in (left, right)]
                writer.writerow(((frame-first)*step, *tips[0], *tips[1]))
    finally:
        scene.frame_set(saved[0], subframe=saved[1])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ['rig','chest','left','right']:
        parser.add_argument(key)
    parser.add_argument('first', type=int)
    parser.add_argument('last', type=int)
    parser.add_argument('path')
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    sample(**vars(args))
