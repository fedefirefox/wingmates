# From an asset sketch to a playable test

Use this with a rig, garment or building you have permission to edit. Work on a duplicate. Keep the source, rig version, coordinate units, rest pose, target camera, exact frames and an untouched baseline together. One agent proposes a change. Another repeats the same action in the packaged game and reports a failure frame or a measured improvement. Record what remains untested.

## Pick the smallest setup

The paths below start at the installed `skills` directory. Run shell examples from that directory. Replace example names and dimensions with your own. Use a new output filename for each pass.

| Task | Bring separately | Check before starting |
|---|---|---|
| Inspect a model, capture poses, export traces | Blender with its bundled Python and NumPy | Open a trusted copy, identify the active view layer, mesh, action and bone names. Use background mode with auto-execution disabled. |
| Analyze an export | Python 3.10+ | Use a separate environment. Install only needed packages. Array work uses NumPy, detail and lining searches add SciPy. Image metrics use Pillow. |
| Inspect import and material slots | Unreal Editor with Python enabled | Use the project’s matching editor version. Read one duplicate asset first. Never run editor imports during a shared cook. |
| Review a local recording | FFmpeg on PATH or a path passed with `--ffmpeg` | Confirm the executable can read the clip. Check the original frame rate and keep adjacent frames. |

The plugin supplies connectors and examples. You choose the external programs and supply the source data. Numeric files use real values, one coordinate frame and no pickled objects. Save the software versions with the review.

## 1. Start with a silhouette

Ask what the player needs to read from the camera. Sketch the spread, loaded and folded poses. Use the same lens and framing across variants. In a trusted Blender file, place the mesh in an in-place action and sample corresponding frames.

```sh
blender -b --disable-autoexec rig.blend -t 1 --python-exit-code 1 -P blender-export/scripts/pose_sheet.py -- Body poses.png 1 9 17 25
```

The top row looks from negative Y, the bottom from positive X. Each column is one frame. A single bounds calculation preserves the size changes within the sheet. Compare the gaps at a joint, the limb outline and the clearance around the rider. A translation across the scene shrinks the subject, so sample a stationary copy. Workbench lighting removes distracting textures. Check materials in the engine later.

## 2. Try a proportional change with numbers

This small exercise builds a chain with a raised tip, a weighted skin patch and a taper. Run it in Python. All inputs are synthetic, and the examples assume metres.

```python
from pathlib import Path
import numpy as np
import runpy

def load(skill, name):
    return runpy.run_path(str(Path(skill)/'scripts'/(name+'.py')))

resize = load('flight','resize_chain')['resize']
xyz = [[[0,0,0],[0,1,0],[0,1,.5]], [[0,0,0],[0,0,1],[0,.5,1]]]
trial = resize(xyz, [-1,0,1], [1,1.25,1])
assert np.allclose(trial[0,2], [0,1.25,.5])
assert np.allclose(trial[1,2], [0,.5,1.25])

fit = load('blender-export','capsule_fit')['fit']
guides = [[[0,0,0,.3],[1,0,0,.15]]]
skin = fit([[0,.4,0],[1,.4,0]], [1,0], guides, .02)
assert np.allclose(skin, [[0,.38,0],[1,.4,0]])

rows = load('blender-export','scale_rows')['rows']
layout = list(rows([(0,.3),(1,.12)], 24, 1.3))
assert layout[0][-1] > layout[-1][-1]
```

- **Chain.** Joint positions have shape (frames, joints, 3). Each parent precedes its children. A root has parent −1 and ratio 1. The child follows the changed parent even if its own segment ratio stays 1. Inspect the whole stroke. Refit membrane helpers, sockets and collision separately.
- **Sculpt.** A guide consists of two XYZ endpoints, each with a radius. The nearest radial surface of the union controls a bounded step. Weights run from 0 to 1. Protect seams, the opposite limb and fittings. Points on an axis have no preferred radial direction. The approximation can crease where guides meet. Judge the outline before repeating.
- **Scales.** Provide increasing X stations and positive radii. Each output row gives ring, column, center XYZ, angle in radians, width and pitch. The rings are staggered and the pitch falls with the radius. Use the centers to instance your own detail geometry, align with local normals and test the overlap on a bend. The straight taper does not know the curvature of a spine.

## 3. Connect Blender and Python without flattening the source

For the Blender console, set `root` to your installed skills directory and `work` to an existing empty scratch directory. Both are pathlib paths. Use base meshes in Object Mode. The sculpt must retain the body’s original vertex order. Apply no geometry-changing modifier between export and preview.

```python
import bpy, runpy, numpy as np
from pathlib import Path
root = Path('/path/to/skills')
work = Path('/path/to/study')
bridge = runpy.run_path(str(root/'blender-export/scripts/mesh_bridge.py'))
body, changed, detail = [bpy.data.objects[n] for n in ('Body','Sculpt','Trim')]
influence = np.ones(len(detail.data.vertices))
influence[0] = 0
bridge['export_layers'](work/'layers.npz', body, changed, detail, influence)
```

In the external Python environment run `python retarget/scripts/follow_skin.py /path/to/study/layers.npz /path/to/study/moved.npy --reach 0.05`. The radius uses the exported world units. A nearby point on a different limb can be closer than its own skin. Restrict the inputs to the intended patch. Zero out weights for rigid attachments.

In the same Blender console run the following.

```python
preview = bridge['preview'](detail, work/'moved.npy')
bpy.context.view_layer.update()
assert preview.data != detail.data
assert np.allclose(bridge['points'](preview)[0], bridge['points'](detail)[0])
```

The preview is an independent static mesh. Compare it with the original and check its location in two views. Preserve the rigged master. For a lining, export inner points, outward normals and outer points as `inner`, `normal` and `outer` in an NPZ. Run `python clothing/scripts/layer_gap.py jacket.npz --reach .02 --gap .002`. Inspect the reported pair and the excluded points. Follow with the strain test in the clothing skill. A nearest tangent plane can miss a crossing at a seam.

## 4. Test the motion, then the playable route

```sh
blender -b --disable-autoexec rig.blend -t 1 --python-exit-code 1 -P flight/scripts/blender_trace.py -- Rig Chest Left Right 1 96 take.csv
python flight/scripts/wing_motion.py take.csv --low -0.4 --high 0.8 --max-gap 0.05
```

Use a Z-up rest skeleton. The connector exports bone tails in armature units at the scene frame rate, including the end frame. It removes chest translation and rotation while keeping the neutral orientation. A rigid turn of the torso alone should leave the result unchanged. Pick height gates inside a real stroke and a gap slightly above the frame interval. Check the visible tips as skin can extend past the bones.

For a passage, record `station,left,right,ceiling,x,width,height` in a CSV. All bounds use the same cross-section, floor origin and units. Measure the envelope of the pose at each station. Run `python cities/scripts/clearance.py passage.csv --margin .1`. A failure gives the station and side. Sweep the actual collision shape between stations, turn the camera near the wall and repeat while mounted.

For combat, sample one uninterrupted attack in `seconds,planted,foot_x,foot_y,foot_z,tip_x,tip_y,tip_z,impact` order. Use 0 or 1 for the flags, world coordinates for the planted foot and a consistent reference frame for the weapon. Run `python combat/scripts/strike_trace.py duel.csv --max-gap .04`. Watch the highest drift and peak speed frames alongside the contact event. Check a miss and an interrupted swing as well.

## 5. Hand off evidence

Run the Blender mesh report and Unreal mesh check as described in the import skills. A static mesh check cannot certify an animated rig. Record a playable route, capture the two takes at equal settings and check matching motion. Run `python playtest/scripts/frame_flash.py lake.mp4 --threshold 35` on each separately. The script streams grayscale frames through FFmpeg and retains three tile grids. A single spike shared by both clips disappears in a direct difference. Inspect the source frames around every suspect time. Fast pans and cuts trigger the same detector.

Hand back the change, baseline and candidate filenames, software versions, sample counts, measurements, failure frames, in-game result and unresolved issues. Keep the original if the evidence only demonstrates an offline improvement.
