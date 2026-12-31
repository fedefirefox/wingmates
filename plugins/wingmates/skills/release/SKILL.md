---
name: release
description: "Decide whether a game build can leave testing, preserve reproducible history and prepare a safe public project summary."
---

# Close a build

1. Freeze tag, source revision, engine and plugin versions, dependency list, cook settings, target and previous playable fallback. Preserve saves separately. Confirm every priority blocker has evidence and a reviewer.
2. Run from the exported directory without editor assumptions. Test boot, actual play, input, load, save, exit and upgrade on a duplicate profile. Include a clean-machine check before public release. Record size, hashes, unique checks, retries and limitations.
3. Archive the manifest, release notes, comparison evidence and tracker snapshot by tag. A compiled candidate is still a trial. Obtain release authorization separately from testing.
4. For publication review rights for every dependency and separate game, code, data and artwork. Publish only approved summaries. Exclude secrets, personal paths, private boards, binaries and source assets by default. Verify links and download integrity independently.

Measure the extracted folder with [check_size.py](scripts/check_size.py). Compare an idle independent copy using [verify_copy.py](scripts/verify_copy.py) before launching it.
