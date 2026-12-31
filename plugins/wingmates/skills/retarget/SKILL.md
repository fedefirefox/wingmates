---
name: retarget
description: "Transfer locomotion from a compatible animation source to an Unreal character or custom rigid controls and prevent sliding."
---

# Transfer movement between rigs

1. Verify permitted clip use. Compare source and target rest poses, hierarchy, scale, root axes, frame rate and intended root motion. Map chains semantically, including pelvis, feet and weapon hands.
2. Test one stride and turn. For a skeletal target evaluate Unreal IK Rig and IK Retargeter with matching base poses and explicit goals. For rigid controls sample local transforms against the bind pose, convert axes once and preserve required translations.
3. Choose one owner for world travel. Root motion plus controller displacement can double the stride. Compare ground speed, planted-foot drift, knee direction and loop seam over several cycles.
4. Transfer only validated clips. Test walk to sprint, sudden stop and side step across slopes. Check foot contacts and hand sockets after compression in the packaged game.

Check [FBX timing](scripts/fbx_timing.py) for compatible single-take exports. Compare [joint positions](scripts/compare_rig.py) in sampled poses after converting axes and units.

For a sculpt revision, [carry loose details](scripts/follow_skin.py) using corresponding vertices. Mask rigid attachments. Check socket positions, seams and motion before transferring any animation.
