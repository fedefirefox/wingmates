---
name: locomotion
description: "Tune playable character locomotion, crouch, jumps, dodges and mantling in Unreal from motion traces and player inputs."
---

# Keep steps connected

1. Record straight travel, reverse, side steps, a fast turn and a sudden stop. Trace stick, state, speed, hip height, stride phase, foot contacts and root displacement over time. Check the correct clip is actually sampled.
2. Match speed to distance per recorded stride. Synchronize by foot contact when changing clips. Blend directional legs under upper-body actions. If idle flickers, separate enter and exit thresholds or test a short dwell for automatic states. Keep deliberate input immediate.
3. Test crouch clearance before standing. Probe front, top, headroom and destination for a mantle. Align root and capsule to hand contact and climb end. Restore input and collision on interruption.
4. Compare repeated runs at two frame rates on flat ground, turns, slope and stairs. Inspect foot slide, landing compression and time to regain control. Confirm the slide pose actually lowers the character throughout the move.
5. For a horse, chart four hoof contacts from a side view. Check a four-beat walk, diagonal trot, three-beat canter and four-beat gallop with suspension. Paired forelegs and hindlegs can read as a bound. Match stride to speed and verify rider, pelvis and neck through gait changes.
