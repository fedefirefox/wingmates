---
name: materials
description: "Set up an Unreal PBR material from Blender maps, distinguish color from data and diagnose flat trim or lost detail."
---

# Verify a surface

1. Inventory the actual UV set, tangent basis, texture channels, slot names and importer settings. Do not infer packed channels from the filename. In a neutral lit scene compare the same asset under a moving light.
2. Test a known raised feature. If dents read as bumps, check the importer's green conversion before flipping anything. Linear masks, sRGB color, normal compression for normals. Inspect each channel alone.
3. For repeated architecture, align strips to the same trim sheet at consistent texel density. Pad for mips, test distant seams, use instances for tint and broad variation. Separate broad weathering from close weave or scale detail.
4. For metal check reflection source, roughness variation and a beveled edge before brightening color. For dark roofs measure the combined texture and tint.
5. Reload the saved instance. Confirm the visible component's parent, parameters and textures after cooking. Compare near and far at grazing angles.

For hard seams after a patch, use [material_children.py](scripts/material_children.py) in Unreal. Review descendants with static switches or overrides and recook affected instances with their parent.

An Unreal vector parameter can supply only RGB by default. Reading alpha then fails during shader compilation despite a successful save. Connect RGBA or route alpha separately. Cook for the target renderer and check for fallback materials.
