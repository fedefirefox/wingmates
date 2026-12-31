# Studio to gameplay · shortest diagnostic path

## Identity before appearance

- For MetaHuman, check the installed assembly API and examples for `build_meta_human`. Preserve baked skin, eye layers, teeth, wet line, lashes, lid occlusion and parent materials. Confirm compatibility before reusing morphs or replacing the body.
- After rigging compare iris, complexion, makeup and hair with the reference. If rigging resets appearance, reapply the approved look immediately before assembly and inspect baked maps. Preserve linear channels. Avoid premultiplying packed masks when resizing.
- Verify morph names and counts on every required LOD. Reimport onto a versioned duplicate and check for dropped shapes. Rescan fresh dependencies before cooking. Check parent materials if checkerboards appear.
- At runtime print the visible mesh path, slots, parent chain, quality and current LOD. Hide each overlapping face section separately in a disposable test. A body can obscure an independently assembled head.

## Light before sculpt

- Match lens, resolution and renderer to the reference. Confirm settings in the log. Compare active shader models before attributing a difference to the renderer.
- Restore broad key on the reference side, weaker fill and rim. Isolate excess sky fill, background grade and portrait lights spilling onto scenery. Verify subsurface scattering resolution and scene color precision. Compare `r.SSS.HalfRes` and `r.SceneColorFormat` only where supported. Retain a rollback.
- Measure the same skin regions before lens blur. Track current head pose when sampling a runner. Stale coordinates can sample hair and sky. Check the meter under a canopy where a collision ray can miss the leaves.
- Check deep hair shadows and lash depth before recoloring brows. Compare groom and matching cards at portrait distance, 4 m and 10 m. Watch for two catchlights, white halos and a mismatched hairline.

## Acceptance

Use aligned, high-quality frames in sun, shade and interior. Compare cheek brightness, red/green ratio, lit-to-shadow ratio, sclera brightness and highlight clipping. Derive tolerances from the approved reference and shot. Check motion, expression and cost separately. Leave approval open if the player view still looks wrong.
