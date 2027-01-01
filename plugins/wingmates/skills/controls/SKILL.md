---
name: controls
description: "Verify keyboard and gamepad bindings, tap versus hold, aim, HUD prompts and conflicting on-foot or mounted actions."
---

# Test the player’s controls

1. List action, context, input, trigger edge, hold threshold, cancellation and displayed glyph. Trace raw device → active mapping → action → state → visible result. Confirm the actual input backend recognizes the device.
2. Capture one tap, long hold, chord and interrupted hold. Opening a wheel must consume the initiating action. Prevent release from unexpectedly confirming, casting or attacking. Clear latched inputs on pause, dismount and focus loss.
3. Walk, sprint, brake, charge and land near the same obstacle. Running alone must not trigger a destructive action. Compare camera aim with hand or bow origin near a wall.
4. Swap device during a menu. Verify glyph family, dead zone, focus, remapping and returning to play. Test first and third person. Label simulated input separately until a physical controller passes.
5. Change one graphics option, apply, reopen and restart. Compare the saved value, effective renderer setting and matching view. Switch presets, check override precedence and restore defaults. State which changes require a restart. A menu readback alone cannot prove the effect rendered.
