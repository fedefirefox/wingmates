---
name: playtest
description: "Verify a packaged Unreal change with an isolated cook, resource limits, real input and comparable gameplay footage."
---

# Prove the build

1. Compile before long asset jobs. Cook one reversible slice with dependencies. Check container inventory, mount order, hashes, materials and textures.
2. Confirm input passed the menu and reached the intended world. Log visible meshes, materials and reasons for rejected actions. Check for missing packages and shader fallbacks. Test altitude and clearance extremes.
3. Match time, weather, route, controls, resolution and preset. Check camera clearance in a still. Record normal speed, CPU/GPU frame times and VRAM. Check sound separately after silent benchmarks.
4. Track minimum free space and page file allocation. Stop only your job at the agreed floor. Preserve saves, baselines and evidence. Separate cooking, filming and regression runs.
5. Test actions, poses, reload and exit. Distinguish retries, stale tests and regressions. Report packaged checks and visual approval separately.

Verify process results, event order and fatal markers with [check_run.py](scripts/check_run.py). Keep logs private.

Record both modes at a fixed time step. Verify matching motion and zero dropped frames. Compare small regions to catch flashes hidden by whole-frame averages.

Scan each take with [frame_flash.py](scripts/frame_flash.py). A patch reading 40, 140, 40 in both clips differs by zero between modes yet jumps 100 levels in each. Inspect adjacent frames at native size, then replay to rule out fast motion or compression.
