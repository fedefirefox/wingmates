---
name: flight
description: "Tune creature or vehicle flight, camera framing, takeoff, diving and obstacle clearance in Unreal."
---

# Keep flight readable

For a flying creature use the [wing and body tests](references/motion.md). Separate camera, path and body before editing a clip.

1. Record a run, push-off, climb, bank, dive, pull-out and landing with the gameplay camera. Log input, speed, normalized pitch, roll, pose weights and wing tips. Mark cuts before measuring jumps.
2. Keep flight path, body attitude and camera pitch distinct. If the tail hides the body during descent, raise the view relative to the back. Keep the horizon readable through a loop.
3. Normalize overlapping weights. Match pose and velocity across handoffs. Keep planted feet fixed until push-off. Reserve destructive impacts for a deliberate input.
4. When resizing, inspect local translations and rotations across every clip. Membrane bones can translate. Measure outer skinned vertices through bank, spread and fold. Derive collision sweep, margins, trails and camera clearance together.
5. Compare a wide lane, narrow gap, canopy and stone wall against baseline at matched speed. Log unintended breakage, forced recovery and the worst continuous-frame jump.

Sample [chase.hpp](scripts/chase.hpp) each frame. Reset on cuts. Compare [camera and body traces](scripts/camera_steps.py) through landing and recovery. Ramp chase lag when releasing a camera lock.

Preview proportions with [resize_chain.py](scripts/resize_chain.py). Export a continuous take with [blender_trace.py](scripts/blender_trace.py). Time complete strokes with [wing_motion.py](scripts/wing_motion.py) and check the rendered outline.
