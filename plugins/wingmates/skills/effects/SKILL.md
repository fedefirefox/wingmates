---
name: effects
description: "Build and profile Unreal fire, weather and magic effects with gameplay timing, particles, materials and audio."
---

# Connect effects to events

1. Start from the gameplay event and the correct world or socket transform. Trace onset, sustained state, cancellation and cleanup. Keep damage and hit decisions independent of particle visibility.
2. For Niagara or existing material effects, inspect scale and bounds in motion. Trace a projectile separately from its trail. Anchor impact fire to the hit surface. Break up a flame card's base and soften intersections with scene depth.
3. Pull spell lights away from skin when the hand clips white. Check smoke and glow in daylight and night. Use compatible time sources for looping motion, breathing and sound. Test pause and resume.
4. Compare GPU time, overdraw and peak live emitters on a fixed route. Test a burst, repeated casts and leaving the district. Check for invisible damage, orphaned emitters and voices that never stop.
