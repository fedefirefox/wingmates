# Choose an art target before changing the asset

Record the intended player action, camera distance, target hardware, art reference and a visible acceptance test. Blender supports all these approaches. A blockout describes a stage of work. Stylized and realistic describe possible finished directions.

| Approach | Blender | Unreal Engine | Check |
|---|---|---|---|
| Blockout | Build simple volumes at measured scale. Set the pivot and test joint ranges. | Use flat materials, collision proxies and the gameplay camera. | Can players recognize the object, use it and pass through every opening? |
| Stylized | Design a recognizable outline and deliberately simplify planes, color groups and motion. | Control the palette, shadow shapes and edge highlights. Preserve authored normals where required. | Does the silhouette still read at distance, in motion and against a busy background? |
| Realistic | Match proportions to references. Support deformation around joints and model edges that catch light. | Validate texture channels, physically based materials, exposure, shadows and detail transitions. | Compare matching camera angles in several lighting conditions. Check surface response and frame cost. |

For a face, a blockout can test jaw travel. A stylized face can prioritize readable eyes and a clean profile. A realistic face can require natural skin response, lashes and wet eye reflections. Match the reference style at the actual viewing distance. Do not require a digital human pipeline for a stylized character.

For animation, define whether timing is physically grounded or intentionally exaggerated. Keep contacts, player control and camera framing consistent in either direction.
