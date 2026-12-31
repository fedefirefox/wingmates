---
name: playtest
description: "Verify a packaged Unreal change with an isolated cook, resource limits, real input and comparable gameplay footage."
---

# Prove the build

1. Compile before a long asset job. Cook one reversible slice with all dependencies. Compare the expected container inventory, mount order and hashes. A successful cook once omitted four materials and three textures.
2. Log the mesh and material on the visible component. Search runtime logs for missing packages and shader fallbacks. Confirm input passed the menu and the intended world loaded before assertions.
3. Check one still for camera clearance. Match time, weather, route, controls, resolution and preset. Capture normal speed, CPU/GPU frame times, VRAM and low disk watermark. Verify sound separately if benchmark mode suppresses it.
4. Monitor free space and page file allocation during the run. Stop only your own job at the agreed floor. Keep saves, baselines and proof. Split cook, film and regression into separate turns.
5. Test action, pose, reload and exit. Report distinct cases separately from retries, stale tests separately from regressions. Keep packaged proof and visual approval separate.
