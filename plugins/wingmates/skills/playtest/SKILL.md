---
name: playtest
description: "Verify a packaged Unreal change with an isolated cook, resource limits, real input and comparable gameplay footage."
---

# Prove the build

1. Compile before a long asset job. Cook one reversible slice with all dependencies. Compare the expected container inventory, mount order and hashes. Inspect dependencies for missing materials and textures.
2. Log the visible mesh, material and reasons for rejected actions. Search logs for missing packages and shader fallbacks. Confirm input passed the menu and the intended world loaded before assertions. Test opposite extremes of altitude and clearance.
3. Check one still for camera clearance. Match time, weather, route, controls, resolution and preset. Capture normal speed, CPU/GPU frame times, VRAM and low disk watermark. Verify sound separately if benchmark mode suppresses it.
4. Monitor free space and page file allocation during the run. Stop only your own job at the agreed floor. Keep saves, baselines and proof. Split cook, film and regression into separate turns.
5. Test action, pose, reload and exit. Report distinct cases separately from retries, stale tests separately from regressions. Keep packaged proof and visual approval separate.

Check the isolated process record, ordered events, terminal result and fatal markers with [check_run.py](scripts/check_run.py). Keep logs outside the public repository.

Record both modes at a fixed time step. Check motion samples and dropped frames. Whole-frame averages can hide a brief flash. Compare smaller regions, then inspect outliers and adjacent frames at native size. Allow for compression noise.
