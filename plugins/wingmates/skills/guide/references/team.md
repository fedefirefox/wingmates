# Two agents, one game

## Before editing

Read the project's own instructions. Ask what the player should see or feel and define a counterexample. Record baseline tag, engine, Blender version, hardware, free storage, rights, budget, target device, comparison view and rollback. Find the engine's native example before writing a replacement.

Without a playable baseline, make B00 the smallest representative loop. Boot into a greybox, move, interact, save, reload and exit. Record the camera route, frame times and exact package manifest. Compare later changes against B00 until another build is accepted.

The human sets priorities and accepts visual quality. Claude Code and Codex are peers. Name the integration lead for this build and the reviewer. Switch only with an explicit handoff. A new request gets a ticket before work. P0 blocks this build, P1 is a target, P2 an improvement and P3 a later idea. Preserve the current task unless priority changes.

## Conversation

One numbered board, one task list, one build history. Read new messages and live claims at start, before integration and after long jobs. Address a question to a peer by name. Reply with the original number and a measurement or decision. A posted question is still pending until answered. Do not invent a reply.

Example exchange, reconstructed from a portrait failure

- 01 · Lead → Reviewer · Can you check which head is visible in the packaged shot? I own assembly.
- 02 · Reviewer → Lead · Re 01. The new head loaded. The older body still drew a second head. Toggle the older section and log both meshes.
- 03 · Lead → Reviewer · Re 02. Candidate B is ready. Compare front and quarter views with A under the same exposure.
- 04 · Reviewer → Lead · Identity fixed. Tracking the remaining highlight issue separately. The portrait still needs human approval.

## Optional local tracker

Only for a new shared checkout without another board. With user authorization run `python path/to/guide/scripts/wm.py init` once in the game root. Point both agents at the same folder. No server or background watcher. The SQLite log in `.wingmates/` is authoritative. Back up this private folder when idle. Keep it out of public archives.

```sh
python .wingmates/wm.py read --since 0
python .wingmates/wm.py want Claude F1 B01 P0 "Fix the duplicate face" "One visible head through the LOD switch"
python .wingmates/wm.py claim Claude F1 Source/Portrait
python .wingmates/wm.py post Claude F1 question "Codex, verify mesh identity in the last film"
python .wingmates/wm.py post Codex F1 reply "Re 3. Both components draw. Inspect the old body section."
python .wingmates/wm.py stage Claude F1 written notes/diff.txt "Disabled only the legacy head"
python .wingmates/wm.py claim Claude F1 Source/Portrait "@build"
python .wingmates/wm.py stage Claude F1 built notes/cook.log "Candidate B cooked with all parents"
python .wingmates/wm.py stage Claude F1 tested notes/review.md "Matched run and visual review recorded"
python .wingmates/wm.py post Claude F1 handoff "B01, F1, review in notes/review.md, no jobs running. Next check save migration."
python .wingmates/wm.py release Claude F1 "B ready for the lead"
python .wingmates/wm.py ship Lead B01 notes/manifest.txt "Accepted private build" --approved
```

Replace example paths and outcomes with real files and observations. A repeat claim by the owner replaces its path list. Claim all needed paths together. A claim protects cooperating agents only. `@build` is a shared reservation, not an engine launcher. Avoid heavy jobs during human play. Split long work into compile, cook, film and test turns. Only the owner releases a claim. To transfer work, post handoff, release and have the new owner claim.

## Across builds

For a test-only ticket claim a separate review directory. Use your written test plan for the written stage, the lead’s shared package manifest for built, and your own results for tested. For example, the reviewer can check a dive against B00 while the lead prepares a portrait change. Never run two copies of the engine together on a constrained machine.

- Keep evidence immutable. Written → built → tested requires a nonempty evidence file each time. Validate in the independent package and compare frames before marking tested. The helper records hashes. Only reviewers can judge the content.
- Before release, a claimant can `reopen Claude F1 written notes/failure.txt "reason"` or, with approval, `defer Claude F1 B02 "reason" --approved`. Releasing a claim does not ship a task.
- Ship only after sign-off. Verify tag, package hash, performance, test results, outstanding limits and rollback in the manifest. Shipping here records a local milestone only. It checks all remaining tasks for that tag, test hashes and reservations. Log subsequent regressions under a new ID and tag.
- Read BOARD.md, TASKS.md and index.html. Run `python .wingmates/wm.py refresh` to rebuild views. Archive the build snapshot, evidence and release record. Publish a separately written summary only.
- On interruption give the next agent the last message number, owner, tag, paths, running job, lowest disk reading, last trusted result, blocker and next exact check. Record one transferable cause, fix and proof in the matching skill.
