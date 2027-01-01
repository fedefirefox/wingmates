---
name: performance
description: "Measure Unreal frame pacing, memory and disk headroom under real gameplay before adjusting quality or LODs."
---

# Diagnose a stutter or a change of detail

1. Hold camera, scene, weather, preset and actual render scale fixed. Separate cold loading from steady travel. Alternate baseline and candidate on the same route with recording, compiles and transfers off. Log game thread, render thread, GPU and time over budget.
2. A steady frame rate can hide a roof changing colour. Follow the [LOD field guide](references/continuous-lod.md). Scan separate fixed-rate films with [lod_steps.py](scripts/lod_steps.py). Inspect flagged frames. Distinguish a missing object from a level swap, camera jolt or a lighting change.
3. Toggle one suspect pass at a time. Compare streaming, shadows, reflections and hair. Reject a cheaper variant that loses defining detail. Save the original preset.
4. Record RAM, VRAM, page file use and minimum free storage. Capture can grow paging faster than the recording. Leave paging enabled and stop your own jobs at the agreed floor.

Run [profile_summary.py](scripts/profile_summary.py) on matched Unreal CSV windows. A fixed frame count covers different ground at different speeds. Use [paired_frames.py](scripts/paired_frames.py) to compare shared views. Report overlap, missing samples, full-route FPS, p95, p99 and worst frames separately. Recheck in an independent package. Offscreen timing cannot measure input latency.
