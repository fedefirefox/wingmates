---
name: terrain-water
description: "Diagnose terrain seams, repetitive mountains, river discontinuities and drift between the playable world and the map."
---

# Join mountain and water

1. Pick surveyed landmarks in world space. Fit and test the map transform on separate landmarks. Verify handedness, aspect ratio and pixel origin. Preserve intentional valleys when updating markers.
2. Form a main ridge, varied side ridges and converging drainage. Sample identical world coordinates on shared tile edges. Match triangulation where two surfaces meet. Avoid unstable per-tile noise at seams.
3. Recompute slopes after erosion or cuts. Use height and slope for vegetation and snow. Blend projections on cliffs to prevent vertical texture streaks. Avoid coplanar skins and overlapping rock and grass detail.
4. Rebuild water from final heights. Walk each tributary downstream, checking lake and sea levels, abrupt steps and bridge clearance. Recheck roads, spawns and map markers.
5. Prefetch along travel. Add hysteresis at borders. Blend coarse and fine heights and reveal the skyline only with its adjoining tiles. Test low passes and reversals.

Use [atlas.hpp](scripts/atlas.hpp) for a north-up survey. Check an independent landmark and edge pins.

Count reflection captures behind ridges. Compare full and cropped mirrors, adjusting projection and texture coordinates together. If a moving wing changes the whole lake, isolate screen-space reflections from the separate capture. Test distant shores, nearby rivers, fast banks and hidden water on every preset. Reject stale or clipped reflections.
