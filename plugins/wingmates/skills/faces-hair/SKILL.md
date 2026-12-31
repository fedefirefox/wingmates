---
name: faces-hair
description: "Diagnose flat faces, eye focus, groom silhouette or hair popping between MetaHuman previews and Unreal gameplay."
---

# Match the portrait in play

For a studio-to-game mismatch use the [MetaHuman diagnosis](references/portrait.md) before resculpting. A new head once loaded behind the old face.

1. Preserve the assembled head, its rig, material instances and groom bindings. Log which components, meshes and material parents actually draw. Compare front, three-quarter, eyes and torso at fixed focal length and exposure.
2. Reproduce the workshop lighting in game before changing skin. Inspect cheek-to-nose contrast, brow coverage, iris direction, lid occlusion and focus in both eyes. Check whether a highlight or shadow is already painted in.
3. Sample hair silhouette and clipped highlights in shade and noon sun. Set shape and density before dye. Match distant cards to the same groom and scalp. Where lower levels have different vertices, transfer using neighboring surface samples rather than vertex indices.
4. Test a continuous approach, head turn, blink and speech. Inspect temples, hairline gaps, lashes, teeth and neck seam. Repeat in the packaged renderer at two quality levels. Record the first failing distance.
