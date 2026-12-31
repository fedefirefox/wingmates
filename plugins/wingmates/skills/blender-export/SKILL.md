---
name: blender-export
description: "Prepare a duplicate Blender prop for Unreal FBX import with screen LODs, collision hulls and a measurable round trip."
---

# Export a measurable prop

1. Duplicate the source and its mesh data. Record evaluated world bounds in centimetres, pivot, handedness, UV layers, material slot usage and triangle counts. Resolve negative scale and normals on the copy. Do not apply transforms blindly to an armature.
2. Inspect degenerate faces. Measure lost area before cleanup. A tiny edge can collapse during import even if the surface appears intact. Keep a rollback and recheck silhouette, UVs and seams.
3. Preserve the high-detail level. Reduce copies against projected size. Use closed convex UCX_<mesh>_00 parts, separate jambs and lintel for doors. A box-shaped UCX is still a convex hull.
4. Verify the files on disk even when the exporter lists every level. Export a base with hulls and each lower level as an explicit FBX. Reimport into an empty file, compare actual geometry, bounds and slots, then import levels onto the same Unreal mesh.
5. Reject missing levels, material drift or a blocked opening. Record deviations before cooking.

Run [mesh_report.py](scripts/mesh_report.py) in Blender on the named meshes before export and after reimport. Save the JSON after WM_MESH for the Unreal import check.

Compare [clay poses](scripts/pose_sheet.py) at fixed scale. Test [tapered guides](scripts/capsule_fit.py) and [staggered rows](scripts/scale_rows.py) on duplicates. [Exchange vertices](scripts/mesh_bridge.py) in world space.
