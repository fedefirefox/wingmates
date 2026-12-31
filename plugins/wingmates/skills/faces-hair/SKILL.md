---
name: faces-hair
description: "Diagnose flat faces, eye focus, groom silhouette or hair popping between MetaHuman previews and Unreal gameplay."
---

# Match the portrait in play

Check silhouette and expression against the art target. For realistic skin use the [portrait diagnosis](references/portrait.md). Toggle overlapping face sections before resculpting.

1. Preserve the assembled head, its rig, material instances and groom bindings. Log which components, meshes and material parents actually draw. Compare front, three-quarter, eyes and torso at fixed focal length and exposure.
2. Reproduce the workshop lighting in game before changing skin. Inspect cheek-to-nose contrast, brow coverage, iris direction, lid occlusion and focus in both eyes. Check whether a highlight or shadow is already painted in.
3. Sample hair silhouette and clipped highlights in shade and noon sun. Set shape and density before dye. Match distant cards to the same groom and scalp. Where lower levels have different vertices, transfer using neighboring surface samples.
4. Test a continuous approach, head turn, blink and speech. Inspect temples, hairline gaps, lashes, teeth and neck seam. Repeat in the packaged renderer at two quality levels. Record the first failing distance.

Compare aligned skin or hair patches with [portrait_metrics.py](scripts/portrait_metrics.py). Use matched sRGB frames and review motion separately.

If a groom looks fuzzy, run [strand_shape.py](scripts/strand_shape.py) at matched point spacing. Inspect the worst strand under one broad light before changing sheen. Count skipped strands.
