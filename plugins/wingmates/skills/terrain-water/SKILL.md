---
name: terrain-water
description: "Diagnose terrain seams, repetitive mountains, river discontinuities and drift between the playable world and the map."
---

# Join mountain and water

1. Pick surveyed landmarks in world space. Fit and test the map transform on separate landmarks. Verify handedness, aspect ratio and pixel origin. Preserve intentional valleys when updating markers.
2. Form a main ridge, varied side ridges and converging drainage. Sample identical world coordinates on shared tile edges. Match triangulation where two surfaces meet. Avoid unstable per-tile noise at seams.
3. Recompute slopes after erosion or cuts. Use height and slope for vegetation and snow. Blend projections on cliffs to prevent vertical texture streaks. Avoid coplanar skins and overlapping rock and grass detail.
4. Rebuild water from final heights. Walk each tributary downstream, checking lake and sea levels, abrupt steps and bridge clearance. Recheck roads, spawns and map markers.
5. Capture low, middle and high passes plus one continuous ground route. Log the worst seam coordinate, frame time and affected tile before repair.

For a north-up survey use [atlas.hpp](scripts/atlas.hpp) for world coordinates, map pixels and zoom. Test a landmark outside the calibration set and a pin at each edge.

A lake behind a ridge can still trigger a second render. Count capture requests, then test terrain occlusion and a cropped reflection separately. Adjust the projection and texture coordinates together to preserve pixel density. Compare against a full capture through a fast bank. Reject stale water, flashes and clipped shorelines.
