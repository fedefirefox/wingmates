---
name: tunnels
description: "Build and debug hidden entrances and continuous transitions between open terrain and underground Unreal levels."
---

# Hide the tunnel seam

1. Sample roof, floor, sides and original back wall along the whole path. Cut only a unique copy of a repeated wall. Keep mesh and collision openings consistent.
2. For separate spaces, duplicate a blind bend with matching dimensions, light and landmarks. Preload the destination. Map the actor, mount, velocity, camera and previous camera pose through the same rigid transform. Switch local fog and lighting at the hidden crossing.
3. Load land data before any underground spawn or floor query. Defer sky-dependent setup until the sky exists. Check the first return to daylight for invalid references.
4. Verify the test actually entered the journey. Multiple distant tunnels once failed because the driver was still in the menu.
5. Walk and ride both ways, reverse mid-turn and reload inside. Inspect each frame for a flash, a blocked floor or a camera jump. Record both sides of the seam.
