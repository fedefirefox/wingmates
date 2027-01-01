---
name: unreal-import
description: "Debug FBX or glTF handoff in Unreal, including dropped collision, wrong normals, material loss and inactive LODs."
---

# Check the Unreal import

1. Use a disposable project or isolated content path. Log engine version, importer and actual asset names. Inspect the saved mesh after reload. Match bounds, pivot, triangle counts per level, slots, UVs and hulls to the Blender manifest.
2. If Interchange drops UCX, compare importers on a duplicate. Set importer options before startup. If screen thresholds read zero or shaders cannot compile, repeat with rendering enabled.
3. Check color as sRGB and masks as linear. For glTF ORM verify actual channel packing first. Roughness normally uses G and metal B. Convert a GL normal to the target convention once, accounting for importer flips.
4. Trace the center and a known miss using the gameplay channel. Test a passage from both sides. Walk the camera through every LOD boundary in the package. Zero thresholds or uncompiled materials need investigation.
5. Use [check_mesh.py](scripts/check_mesh.py) to compare a static mesh against the Blender report. Set expected convex hull count explicitly. Axis swaps can pass a bounds check, so verify orientation in play.
6. Force each level on a duplicate. Check slot order, mask coverage and silhouette. Fly both ways with automatic selection. If a recook changes colour, isolate the cooked override before editing textures. See the performance skill for transition tests.
