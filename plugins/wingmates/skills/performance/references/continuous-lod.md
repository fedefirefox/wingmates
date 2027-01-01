# Keep a skyline continuous during fast travel

Start with one recognisable roof, cliff or tree. Record the approach, retreat, a lateral pass along the boundary and a fast reversal. Repeat at walking speed and maximum flight speed. Match field of view, weather, sun, exposure, internal resolution and camera samples. Keep the original assets and a way to disable each experiment.

## Identify the cause before changing a distance

| Symptom | Isolate it | Try first |
| --- | --- | --- |
| A whole town arrives together | Log request, completion and first visible frame for each district. Hold mesh detail fixed. | Keep a distant roofline visible. Prepare nearby districts offscreen, nearest first, and limit registration work per frame. |
| A roof flashes pale or black while its outline stays fixed | Force each level at the same distance and compare unlit colour, then lit colour. | Match average brightness, texture mip coverage, roughness and normals before adding any fade. |
| A tree thins, then fills in | Inspect the crown against the sky with wind held still. Compare near mesh, simplified branches, distant cards and final culling separately. | Keep the crown until the next representation covers it. Match canopy area, leaf mask mips, pivot, trunk thickness and tint. |
| A few giant trees or a cliff switch in one frame | Freeze streaming and move the camera across a single LOD boundary. Check the actual component type, material and slot overrides. | Try a dithered transition only on the offending surfaces. Compare ordinary trees and walls for unintended cost. |
| An entire ridge shifts or exposes the sky | Fly along a tile border, reverse and watch request churn. | Keep the previous skyline visible until replacement tiles are ready. Align shared edges and blend coarse heights toward fine heights. |
| A single bright frame vanishes | Compare the frame before and after. Check exposure, shadow updates and reflection captures. | Use the playtest flash check. The persistent-step test intentionally rejects short spikes. |

## Test selective fading in Unreal

1. In a duplicate, build a hard-switch control. Compare the same mesh rendered alone, as an instance and in a hierarchical instanced static mesh (HISM) group. Confirm the active mesh actually has authored levels and that the renderer uses them. Check Nanite, proxy swaps and distance culling separately.
2. On the conventional HISM path, test **Dithered LOD Transition** on the relevant materials. Use dedicated instances with the appropriate base-property override or dedicated parents. Check every visible section, including bark and leaves. Avoid changing a shared town or woodland parent for one object.
3. Record the target engine version, anti-aliasing method, effective console values and cooked material permutations. In a tested HISM configuration, varying `lod.TemporalLag` from 0 to 0.6 seconds changed the blend. Treat that as a paired experiment. Verify both endpoints on film before adopting either. Do not rely on a similarly named fade setting or assume the same behavior for every rendering path.
4. Inspect ghosting, double silhouettes, masked overdraw, shadow changes and a fast reversal halfway through. A shorter fade can still pay a material cost on every wall. Compare ordinary scenery outside the target region and measure base pass, depth and shadows. Roll back broad changes if matched colours give the same result.
5. If foliage changes colour only after cooking, compare a known-good cooked package with a single replacement. Verify mount order, parent, overrides, textures and shader output. A conspicuous diagnostic colour on a disposable duplicate tests whether the intended material reaches the screen. If it never appears, isolate the dependency and restore the verified asset before tuning colour.

## Separate streaming, picture changes and speed

Estimate lead distance from travel speed times observed high-percentile load and registration time, plus a measured safety margin. Add different entry and exit thresholds to prevent constant reloads at borders. Discard obsolete jobs after a turn. Keep collision and interaction consistent while visual levels overlap. Test a fast travel arrival separately.

Run `python lod_steps.py approach.mp4 --fps 60` with NumPy and FFmpeg on a **continuous constant-rate** take. Use the real recording rate. Keep at least eight extra frame intervals either side. Each candidate compares an RGB step to its neighbors and tests whether it persists. Inspect the reported frame, its predecessor and the following four at full size. Coordinates are normalized from the upper left. Score per second covers the tested intervals only.

Compare matched runs with the same tool version. Fast occlusion, particles and camera movement can score highly. Small distant details, slow fades, full-screen colour shifts and transitions near the ends may escape detection. Never treat a score as a visual sign-off. Record the worst visible fault for each route, then repeat in real time without capture. Record frame counts above the chosen budgets, the longest stall and the setting that restores the baseline.

## Decide what to keep

Test a small matrix on each route. Keep the unfaded control, the colour-matched version, a selective fade and a shared-material fade separate. Swap only one material group per pass. Repeat in alternating order, logging background load and both requested and effective detail distances. A higher preset may already draw more geometry before a new feature is enabled.

Report each route separately. Averages can improve while individual frames still miss the target. If one run stalls, locate the camera sample, inspect loading, CPU and GPU timing there, and repeat before attributing a cause. Collect independent evidence for smooth motion, a stable image and responsive input.
