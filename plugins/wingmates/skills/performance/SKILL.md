---
name: performance
description: "Measure Unreal frame pacing, memory and disk headroom under real gameplay before adjusting quality or LODs."
---

# Find the bottleneck

1. Keep camera, scene, weather, preset and resolution fixed. Warm caches, record frame times and distinguish game thread, render thread, GPU and recording stalls. Compare median and slow frames with and without capture.
2. Toggle one suspect pass in a duplicate run. Check screen percentage, streaming, hair lighting, reflection captures and fill rate separately. Preserve the original preset. Reject a faster variant that loses the defining detail at the target distance.
3. Log RAM, VRAM, allocated and used page file, and minimum free storage throughout. Capture can grow the page file faster than the recorded files. Do not delete or disable the page file. Split large jobs and stop your own process at the agreed floor.
4. Verify the same travel route in an independent package. Report hardware, sample count, timing distribution, visual differences and rollback.

Run [profile_summary.py](scripts/profile_summary.py) on matched Unreal CSV windows. Check missing sample counts before comparing medians and p95.

A fixed frame count can cover less ground in a faster run. Match unique camera samples and the **actual internal render scale**. Use [paired_frames.py](scripts/paired_frames.py) on two prepared tables. Report how much overlaps, full-route FPS and p99 separately. Offscreen timing cannot measure input-to-display delay.

For street hitches, mark the frames entering and leaving portrait mode. Test fixed resolution and fixed hair or shadow settings separately. Correlation alone does not identify the cause.
