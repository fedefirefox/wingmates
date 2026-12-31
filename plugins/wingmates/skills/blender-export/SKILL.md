---
name: blender-export
description: "Prepare a duplicate Blender prop for Unreal FBX import with screen LODs, collision hulls and a measurable round trip."
---

# Export a measurable prop

1. Duplicate the source and its mesh data. Record evaluated world bounds in centimetres, pivot, handedness, UV layers, material slot usage and triangle counts. Resolve negative scale and normals on the copy. Do not apply transforms blindly to an armature.
2. Inspect degenerate faces. Measure lost area before cleanup. In one 90 cm fixture, 216 near-collapsed triangles explained a count mismatch. Keep a rollback and recheck silhouette, UVs and seams.
3. Preserve the high-detail level. Reduce copies against projected size. Use closed convex UCX_<mesh>_00 parts, separate jambs and lintel for doors. A box-shaped UCX is still a convex hull.
4. An exporter listed all levels but wrote one. Export a base with hulls and each lower level as an explicit FBX. Reimport into an empty file, compare actual geometry, bounds and slots, then import levels onto the same Unreal mesh.
5. Reject missing levels, material drift or a blocked opening. Record deviations before cooking.
