---
name: release
description: "Decide whether a game build can leave testing, preserve reproducible history and prepare a safe public project summary."
---

# Close a build

1. Freeze tag, source revision, engine and plugin versions, dependency list, cook settings, target and previous playable fallback. Preserve saves separately. Confirm every priority blocker has evidence and a reviewer.
2. Run from the exported directory without editor assumptions. Test boot, actual play, input, load, save, exit and upgrade on a duplicate profile. Include a clean-machine check before public release. Record size, hashes, unique checks, retries and limitations.
3. Archive the manifest, release notes, comparison evidence and tracker snapshot by tag. A compiled candidate is still a trial. Obtain release authorization separately from testing.
4. Check redistribution rights separately for code, data and artwork. Stage only reviewed files. Include launcher metadata in the inventory before approval. A play session can add saves, logs and dumps even when the executable is unchanged.
5. Check the stage against the separately recorded inventory digest. Freeze it through upload. Hard links save space but edits can reach the original. Never launch from staging.
6. Check processing completion, then open the public page signed out. Verify download order, version, platform, gallery, links and instructions. Check the downloaded bytes independently before reporting a verified round trip.

Measure with [check_size.py](scripts/check_size.py). Use [verify_stage.py](scripts/verify_stage.py) for the upload folder and [verify_copy.py](scripts/verify_copy.py) for an independent download before first launch.
