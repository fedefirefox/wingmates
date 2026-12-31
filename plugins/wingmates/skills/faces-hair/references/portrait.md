# Studio to gameplay · shortest diagnostic path

## Identity before appearance

- In the installed engine inspect MetaHuman Character examples and assembly APIs first. Our build used `build_meta_human`. Preserve baked skin, eye layers, teeth, wet line, lashes, lid occlusion and parent materials. Confirm compatibility before reusing morphs or replacing the body.
- After rigging compare iris, complexion, makeup and hair with the reference. In our pipeline rigging dropped appearance values. Reapply the approved look immediately before assembly and inspect baked maps. Preserve linear channels. Avoid premultiplying packed masks when resizing.
- Verify morph names and counts on every required LOD. Reimporting over an existing mesh once lost shapes. Build a versioned duplicate. Rescan fresh dependencies before cooking. Check parent materials if checkerboards appear.
- At runtime print the visible mesh path, slots, parent chain, quality and current LOD. Toggle old geometry off in a disposable test. A loaded head was hidden beneath an older component.

## Light before sculpt

- Match lens, resolution and renderer to the reference. Confirm settings in the log. Both studio and game used SM5 on one comparison. Changing shader models would have missed the fault.
- Restore broad key on the reference side, weaker fill and rim. Isolate excess sky fill, background grade and portrait lights spilling onto scenery. Verify subsurface scattering resolution and scene color precision. Compare `r.SSS.HalfRes` and `r.SceneColorFormat` only where supported. Retain a rollback.
- Measure the same skin regions before lens blur. Track current head pose when sampling a runner. Stale coordinates sampled hair and sky. Check the meter under a canopy where a collision ray can miss the leaves.
- Check deep hair shadows and lash depth before recoloring brows. Compare groom and matching cards at portrait distance, 4 m and 10 m. Watch for two catchlights, white halos and a mismatched hairline.

## Acceptance

Use aligned, high-quality frames in sun, shade and interior. Compare cheek brightness, red/green ratio, lit-to-shadow ratio, sclera brightness and highlight clipping. One trial measured 0.72 against 0.74 reference brightness and 1.28 against 1.26 red/green. These describe one matched shot only. Check motion, expression and cost separately. Leave approval open if the player view still looks wrong.
