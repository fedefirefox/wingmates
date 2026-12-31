---
name: flight
description: "Diagnose dragon or creature rig motion, camera framing, takeoff, diving and obstacle clearance in Unreal."
---

# Read flight from the saddle

For a dive that feels stiff or hides the animal, use the [flight trials](references/motion.md). Separate camera, path and body before editing a clip.

1. Record a run, push-off, climb, bank, dive, pull-out and landing with the gameplay camera. Log input, speed, normalized pitch, roll, pose weights and wing tips. Mark cuts before measuring jumps.
2. Keep flight path, body attitude and camera pitch distinct. A steep descent once reduced the animal to a tail. Test a view 20–25 degrees above the back as a starting point. Keep the horizon readable through a loop.
3. Normalize overlapping weights. Match pose and velocity across handoffs. Keep planted feet fixed until push-off. Separate running from destructive charging.
4. When resizing, inspect local translations and rotations across every clip. Membrane bones can translate. Measure outer skinned vertices through bank, spread and fold. Derive collision sweep, margins, trails and camera clearance together.
5. Compare a wide lane, narrow gap, canopy and stone wall against baseline at matched speed. Log unintended breakage, forced recovery and the worst continuous-frame jump.
