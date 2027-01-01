# WingMates code library

[C++17 quick start](cpp/README.md) · [Runnable example](cpp/example.cpp) · [C++ tests](tools/test_motion.cpp) · [Python tests](tools/test_tools.py)

Choose a practical problem in the [interactive library](https://fedefirefox.github.io/wingmates/#toolkit). Each entry includes its inputs, a sample call and a verification step. Agents can read the same information under `tools` in [tree.json](docs/tree.json) and open only the relevant skill. The [project brief](plugins/wingmates/skills/guide/references/start.md) and [two-agent protocol](plugins/wingmates/skills/guide/references/team.md) explain how to start from an empty checkout.

These are portable versions of development tools and gameplay calculations. The task board packages the workflow in one local helper. Original project paths, game state, host-specific types, private records, vendor scripts and asset data are excluded. The tools need your own inputs. Numeric examples are starting points.

| Source | Runs in | Problem |
|---|---|---|
| [pose_sheet.py](plugins/wingmates/skills/blender-export/scripts/pose_sheet.py) | Blender | Render a clay pose study |
| [mesh_bridge.py](plugins/wingmates/skills/blender-export/scripts/mesh_bridge.py) | Blender | Exchange a sculpt with Python |
| [capsule_fit.py](plugins/wingmates/skills/blender-export/scripts/capsule_fit.py) | Python · NumPy | Shape a limb with tapered guides |
| [scale_rows.py](plugins/wingmates/skills/blender-export/scripts/scale_rows.py) | Python | Space scales on a taper |
| [follow_skin.py](plugins/wingmates/skills/retarget/scripts/follow_skin.py) | Python · NumPy · SciPy | Move details with a sculpt |
| [blender_trace.py](plugins/wingmates/skills/flight/scripts/blender_trace.py) | Blender | Extract a wingbeat from a rig |
| [resize_chain.py](plugins/wingmates/skills/flight/scripts/resize_chain.py) | Python · NumPy | Try a longer reach |
| [clearance.py](plugins/wingmates/skills/cities/scripts/clearance.py) | Python | Find a tight doorway |
| [layer_gap.py](plugins/wingmates/skills/clothing/scripts/layer_gap.py) | Python · NumPy · SciPy | Check a coat against its lining |
| [strike_trace.py](plugins/wingmates/skills/combat/scripts/strike_trace.py) | Python | Trace the foot through a strike |
| [frame_flash.py](plugins/wingmates/skills/playtest/scripts/frame_flash.py) | FFmpeg · Python · NumPy | Find a one-frame flash |
| [wm.py](plugins/wingmates/skills/guide/scripts/wm.py) | Python | Coordinate two agents |
| [mesh_report.py](plugins/wingmates/skills/blender-export/scripts/mesh_report.py) | Blender | Measure a prop before export |
| [check_mesh.py](plugins/wingmates/skills/unreal-import/scripts/check_mesh.py) | Unreal + Python | Catch a broken import |
| [material_children.py](plugins/wingmates/skills/materials/scripts/material_children.py) | Unreal | Find missing shader updates |
| [portrait_metrics.py](plugins/wingmates/skills/faces-hair/scripts/portrait_metrics.py) | Python + Pillow | Match two portraits |
| [strand_shape.py](plugins/wingmates/skills/faces-hair/scripts/strand_shape.py) | Python + NumPy | Find kinks in a groom |
| [cloth_strain.py](plugins/wingmates/skills/clothing/scripts/cloth_strain.py) | Python + NumPy | Locate stretched edges and new creases |
| [wing_motion.py](plugins/wingmates/skills/flight/scripts/wing_motion.py) | Python | Measure wingbeats and reach |
| [camera_steps.py](plugins/wingmates/skills/flight/scripts/camera_steps.py) | Python | Rank abrupt changes in camera or body velocity and turn rate |
| [fbx_timing.py](plugins/wingmates/skills/retarget/scripts/fbx_timing.py) | Python | Check animation timing |
| [compare_rig.py](plugins/wingmates/skills/retarget/scripts/compare_rig.py) | Python | Trace drifting joints |
| [chase.hpp](plugins/wingmates/skills/flight/scripts/chase.hpp) | C++17 | Keep the horizon readable |
| [atlas.hpp](plugins/wingmates/skills/terrain-water/scripts/atlas.hpp) | C++17 | Keep map pins aligned |
| [mouth.hpp](plugins/wingmates/skills/voice/scripts/mouth.hpp) | C++17 | Time speech to playback |
| [wav_check.py](plugins/wingmates/skills/voice/scripts/wav_check.py) | Python + NumPy | Check sound before import |
| [check_run.py](plugins/wingmates/skills/playtest/scripts/check_run.py) | Python | Catch false test passes |
| [profile_summary.py](plugins/wingmates/skills/performance/scripts/profile_summary.py) | Python | Diagnose frame spikes |
| [paired_frames.py](plugins/wingmates/skills/performance/scripts/paired_frames.py) | Python | Compare matching views at equal render scale |
| [lod_steps.py](plugins/wingmates/skills/performance/scripts/lod_steps.py) | Python | Locate persistent scenery changes in a moving shot |
| [check_size.py](plugins/wingmates/skills/release/scripts/check_size.py) | Python | Measure an extracted game |
| [verify_copy.py](plugins/wingmates/skills/release/scripts/verify_copy.py) | Python | Verify an independent copy |
| [verify_stage.py](plugins/wingmates/skills/release/scripts/verify_stage.py) | Python | Compare a staged upload to an approved inventory |

### Check a release before uploading

Keep both verification scripts together. Record the digest of the reviewed JSON file separately at approval time. Each key is a case-sensitive relative path using forward slashes. Include every launcher file. This example describes one empty file.

```json
{
  "Content/empty.dat": {
    "bytes": 0,
    "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  }
}
```

Run `python verify_stage.py Upload reviewed.json APPROVED_SHA256` with the recorded digest. The tool reads an idle folder, rejects links that redirect traversal, common private data paths, and unexpected, missing or altered files. Hard links between a stage and a frozen source are allowed. Keep the folder unchanged during upload. Review content and rights separately. A matching stage says nothing about the remote copy. For that, compare an independent download with `verify_copy.py` before launch.

## Use the tools

Start with the [3D asset walkthrough](plugins/wingmates/skills/guide/references/asset-workflow.md) for the data layouts, optional software and a complete handoff between Blender, Python, Unreal and FFmpeg. The [working examples](tools/test_tools.py) and [Blender tests](tools/test_blender.py) use synthetic inputs.

- For Python 3.10 or later, start in the relevant script directory or use the path to the installed file. See the module docstring or run `--help` for command-line checks. The portrait tool needs Pillow and the WAV tool needs NumPy. Use a separate environment for these dependencies. Run the board's `init` from the intended project root.
- Run mesh reporting in Blender. For a static prop, use the object names in decreasing detail order. Save just the JSON object in its output. Read back the corresponding saved Unreal asset with the editor helper. The comparison works in regular Python. A valid report cannot guarantee convincing geometry, correct normals or an open doorway.
- Use Unreal's Python console for the two editor functions. Import `runpy` and `json`. Check engine API compatibility in a disposable content path. A material audit can load many assets. Limit the scan to a single folder.
- For C++17, include only the desired header. Keep the chase camera state between frames. Clear it on cuts. Use actual audio time for articulation. Supply your own map calibration and verify a known location in each quadrant. [The executable test](tools/test_motion.cpp) demonstrates calls to all three headers.

### Compare a static prop

In the Blender script directory, use a trusted scene. Replace the sample names with yours.

```sh
blender -b prop.blend --disable-autoexec --python-exit-code 1 -P mesh_report.py -- Prop Prop_LOD1
```

Save the JSON following WM_MESH as `source.json`. In Unreal's Python console, adapt the local script path and the asset name.

```python
import runpy, json
capture = runpy.run_path("path/to/check_mesh.py")["capture"]
print(json.dumps(capture("/Game/Props/SM_Prop")))
```

Save the printed object as `engine.json`. Compare in a terminal. Set the number of expected convex hulls for this mesh.

```sh
python check_mesh.py source.json engine.json --hulls 1
```

### Check a moving character

Use a consistent mesh and camera. Run each command from the containing skill's scripts folder. Record the output beside the source take.

| Command | Input and interpretation |
|---|---|
| `python strand_shape.py groom.npy --limit 0.44` | Numeric XYZ coordinates ordered from root to tip, shape (strands, points, 3). Match sample spacing. Inspect the flagged four-point windows and invalid strands. The score is dimensionless. |
| `python cloth_strain.py outfit.npz --fold-degrees 45` | Numeric arrays `rest` and `pose` of shape (vertices, 3), plus `faces` of shape (triangles, 3) with zero-based integer indices. A ratio of 1 means unchanged edge length. Fold changes compare adjacent triangle normals. Split seams need a visual check. |
| `python wing_motion.py take.csv --low -0.4 --high 0.8 --max-gap 0.03` | One continuous take with [body-relative tip coordinates](plugins/wingmates/skills/flight/references/motion.md#read-a-flight-trace). Review crossing times, peak separation and speed against the film. |

Both groom and garment checks use NumPy with pickle loading disabled. Compare against a rig and pose you trust. A crease can be deliberate and a modeled wing can extend beyond its last joint. None of these values certifies visual quality.

### Compare a route at the same render scale

Run `python paired_frames.py before.csv after.csv` in the performance scripts directory with Python 3.10 or newer. Prepare two CSVs with these columns. Each row represents a single camera sample. Use the same display size, camera pose, gameplay state and precision for scale in both files.

```csv
view,scale_pct,frame_ms
ridge,80,10
bank,80,30
tower,100,80
```

Assign unique view IDs before export. Matching by frame number alone fails when two runs reach the same landmark at different times. If the second run takes 12 and 20 ms at the first two views and drops the tower to 70%, the tool reports two pairs, one scale change and a rise from 50 to 62.5 FPS. It calculates FPS from mean frame time and uses the nearest rank for p95 and p99. Duplicate IDs and zero overlap fail.

Report the excluded views and the full route too. A small overlap can miss the hardest scene. Inspect the matching footage separately for missing details or flashes.

### Test on your machine

In a checkout with Python, Pillow and NumPy, run these commands at the repository root. The first two checks use temporary files. Blender uses its factory cube. The final example uses a C++17 compiler.

```sh
python tools/test_board.py
python tools/test_tools.py
blender -b --factory-startup --disable-autoexec -t 1 --python-exit-code 1 -P tools/test_blender.py
c++ -std=c++17 -Wall -Wextra -Werror tools/test_motion.cpp -o test_motion
./test_motion
```

On Windows, use a Visual Studio developer prompt for the C++ check.

```bat
cl /nologo /EHsc /std:c++17 /W4 /WX tools\test_motion.cpp
test_motion.exe
```

## Separate scenery jumps from camera jolts

1. Run `python lod_steps.py approach.mp4 --fps 60` with NumPy and a separate FFmpeg executable on PATH. Supply the actual constant recording rate. Review the preceding and reported frames at the normalized coordinates. Use `frame_flash.py` for a one-frame change. Compare equivalent routes only. See the [LOD field guide](plugins/wingmates/skills/performance/references/continuous-lod.md) for controls and blind spots.
2. Run `python camera_steps.py camera.csv` and repeat with the subject. Use one shot per file with increasing `time_s,x_cm,y_cm,z_cm,yaw_deg` samples. Review acceleration peaks in cm/s² and degrees/s² against contact or camera release. A stationary hold and steady travel should read zero within rounding error.
3. Recheck the route without recording. Neither tool measures live frame time or proves which system caused a jump.

## Validation scope

- The Python regression suite covers successful and faulty data, including invalid timing, missing joints, dropped collision, malformed profile windows, hidden crashes, altered files and hard-linked copies. The separate board tests cover coordination and evidence.
- In the originating project, the portable comparators rejected two mismatched export reports and accepted two corrected ones. They checked 22 saved animation takes, six portrait samples, two voice recordings, three performance captures and three process records. Six recorded material dependencies exercised the filtering step.
- The Blender smoke test used Blender 5.2.2 with evaluated geometry and a unit change. The C++17 tests ran under MSVC and checked camera behavior at 30 and 120 fps, mouth weights and map projection.
- The Unreal capture adapter has a simulated API test. Material filtering uses recorded dependencies. The portable editor wrappers still need a fresh run in the receiving project's Unreal version. Recheck visual quality and collision in a package before accepting an asset. No private test data ships here.
