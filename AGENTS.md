# Maintaining WingMates

Read plugins/wingmates/skills/guide/SKILL.md first. Treat the two hosts as peers. Use existing project coordination if present. This public repository is never the private board.

## Every game build

Both Codex and Claude Code own this routine. The build lead names one publisher and records the handoff. At session start check for any build or lesson still missing from the live guide. Finish those updates before closing the build.

1. Record each new build tag once in editorial/journal.json. Revise its stage as it advances. Include one player-visible change and an observed outcome or remaining limit. Keep intermediate tests under their parent build unless they are a distinct milestone. Refresh featured builds, counts, dated snapshots and verified video links when relevant.
2. Capture every reusable lesson as it emerges. Edit the shared skill for agents and its plain-language entry in editorial/tree.json for people. Include what failed, why, what worked and how to check it. Label unresolved hypotheses. Keep private examples out. If no lesson changed, record that decision in the private handoff.
3. Run the checks below. Use `python tools/verify.py --build A23 --stage development` with the actual tag and stage. Publish the reviewed files to main, then repeat the command with `--live`. Verify the affected interactions on Pages. Record commit, skill changes, live result and next check on the private board. If blocked, leave the update open for the next agent.

## Checks and boundaries

- Update one SKILL.md for both hosts. Keep the action path short. Move rare diagnostics under references/. Record the observable fault, intervention, verification and remaining limits. Distinguish project observations from tunable suggestions.
- Keep human explanations in editorial/tree.json. Add only reviewed player-visible summaries to editorial/journal.json. Never ingest arbitrary tracker content.
- For a plugin change bump all three manifests and the Claude marketplace entry together. Validate both catalogs, test an isolated install and rerun the board tests.
- Regenerate with python tools/build.py and run python tools/verify.py. Open docs/index.html on desktop and mobile. Check keyboard navigation, deep links, copy controls, filters and license scope. Inspect the staged filenames and diff before pushing.
- Exclude game files, binaries, raw trackers, private evidence, chats, names of participants, credentials and local paths. Do not promote a private trial to a public download.
