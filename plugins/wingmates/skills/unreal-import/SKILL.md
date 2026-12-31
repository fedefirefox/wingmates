---
name: unreal-import
description: "Debug FBX or glTF handoff in Unreal, including dropped collision, wrong normals, material loss and inactive LODs."
---

# Check the Unreal import

1. Use a disposable project or isolated content path. Log engine version, importer and actual asset names. Inspect the saved mesh after reload. Match bounds, pivot, triangle counts per level, slots, UVs and hulls to the Blender manifest.
2. A 5.9 trial lost UCX under Interchange. Compare an alternate importer configured before startup on the duplicate only. A late flag missed initialization. A rendering-enabled commandlet was needed to evaluate materials and screen thresholds.
3. Check color as sRGB and masks as linear. For glTF ORM verify actual channel packing first. Roughness normally uses G and metal B. Convert a GL normal to the target convention once, accounting for importer flips.
4. Trace the center and a known miss using the gameplay channel. Test a passage from both sides. Walk the camera through every LOD boundary in the package. Zero thresholds or uncompiled materials need investigation.
5. A probe measured 19,640 / 13,747 / 7,855 triangles and one hull at 90 cm. These are fixture results, not universal targets or packaged proof.
