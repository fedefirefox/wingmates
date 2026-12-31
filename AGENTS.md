# Maintaining WingMates

Read plugins/wingmates/skills/guide/SKILL.md first. Treat the two hosts as peers. Use existing project coordination if present. This public repository is never the private board.

- Update one SKILL.md for both hosts. Keep the action path short. Move rare diagnostics under references/. Record the observable fault, intervention, verification and remaining limits. Distinguish project observations from tunable suggestions.
- Keep human explanations in editorial/tree.json. Add only reviewed player-visible summaries to editorial/journal.json. Never ingest arbitrary tracker content.
- For a plugin change bump all three manifests and the Claude marketplace entry together. Validate both catalogs, test an isolated install and rerun the board tests.
- Regenerate with python tools/build.py and run python tools/verify.py. Open docs/index.html on desktop and mobile. Check keyboard navigation, deep links, copy controls, filters and license scope. Inspect the staged filenames and diff before pushing.
- Exclude game files, binaries, raw trackers, private evidence, chats, names of participants, credentials and local paths. Do not promote a private trial to a public download.
