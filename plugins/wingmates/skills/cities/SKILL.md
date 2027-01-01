---
name: cities
description: "Plan streamed districts, waterfronts, bridges and moving crowds in large Unreal settlements."
---

# Make a town navigable

1. Measure built shoreline and distances between gates, docks and markets. Lay out main routes and side streets before placing houses. Vary district silhouettes. Keep one passable route through decoration and destruction states.
2. Preload shared meshes, then stream small batches. Profile one turn into the busiest street. Reuse material instances and trim details while checking tint against the actual base color.
3. Spawn near the player outside the camera view. Keep named characters persistent. Give background walkers destinations, simple distant behavior and a measured activation radius. Log rejected placements by reason.
4. Check floors at low and high elevations. In mountain halls trace from the local floor region rather than the summit. Test landing on a crowd separately from stepping onto people.
5. Log active and visible counts, long frames, stalls and refused spawns. Walk gate to quay, fly back, unload and return. Inspect intersections and repeated roofs.
6. Keep the distant roofline while districts load. Spread assembly across frames, prioritizing the approach. Match far roof brightness before enabling fades on shared walls. Compare a second district for unexpected cost and reverse before arrival to check cancellation.

Check a rider or vehicle against sampled widths with [clearance.py](scripts/clearance.py). Trace the actual collision shape and camera through the limiting opening.
