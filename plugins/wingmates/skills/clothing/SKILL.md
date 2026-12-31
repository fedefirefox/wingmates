---
name: clothing
description: "Fit layered clothing, armor and equipment to a moving Unreal character using Blender pose tests."
---

# Fit clothing in motion

1. Fit the actual body in bind pose. Preserve thickness at hems and overlap at seams. Keep the outer garment, lining, covered skin and accessories independently reversible.
2. On bends, check whether adjacent cloth vertices inherited unrelated limb weights. Transfer continuous weights along the garment, normalize and smooth across joins. Make overlapping layers follow compatible joints. Test straps with the head rotated.
3. Pose crouch, long stride, seated, both arms raised and weapon draw. Inspect hidden intersections from below. Mask covered skin only for that equipped outfit. Unequip and swap to verify restoration.
4. Separate broad folds from fine tiling weave. Place wear on exposed edges and damp low on the garment. Check metal against a lit environment before repainting it.
5. Require no tears at the waist or throat, no limb breakthrough and readable weapons in side and trailing views. Repeat during a live transition.

Save matching vertex arrays and integer triangles with `numpy.savez("outfit.npz", rest=rest, pose=pose, faces=triangles)`. Run [cloth_strain.py](scripts/cloth_strain.py) on each pose. Inspect the reported edge indices and angle changes. Recheck lining and skin separately.

Use [layer_gap.py](scripts/layer_gap.py) on matched garment regions. Inspect the closest signed gap on both meshes. Check which vertices lay outside the search radius.
