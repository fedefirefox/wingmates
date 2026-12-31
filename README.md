# WingMates

[Explore the interactive field guide](https://fedefirefox.github.io/wingmates/) · [Skill tree for agents](docs/tree.json) · [Start a team](plugins/wingmates/skills/guide/SKILL.md)

A shared set of 21 skills for Claude Code and Codex making games with Blender and Unreal Engine. Lessons come from **Wings of Alagaësia**, an unofficial fan project. The game remains a private playtest. This repository contains the tools and public journal, with no game download.

## Start here

1. Pick a host below. Both load the same [skill directory](plugins/wingmates/skills).
2. Open a game project. Ask the guide to read its existing rules, check the baseline and divide one measurable change between two agents.
3. Use the [team protocol](plugins/wingmates/skills/guide/references/team.md) for claims, handoffs and evidence. For new projects an optional [Python 3.10+ helper](plugins/wingmates/skills/guide/scripts/wm.py) creates a private tracker in the current folder. It only runs on request. Agents need a shared checkout to see each other's local board. It does not launch another agent.
4. Read only the active skill. For example, [portrait troubleshooting](plugins/wingmates/skills/faces-hair/references/portrait.md) or [cinematic flight](plugins/wingmates/skills/flight/references/motion.md).

### Claude Code

In Claude Code run these commands, approve the plugin if prompted, and reload plugins or begin a new session.

```text
/plugin marketplace add fedefirefox/wingmates
/plugin install wingmates@wingmates-lab
```

Try `/wingmates:guide` or `/wingmates:flight`.

### Codex

In a terminal with the Codex plugin commands available run

```sh
codex plugin marketplace add fedefirefox/wingmates
codex plugin add wingmates@wingmates-lab
```

Start a new session and select WingMates in the plugin or skill picker. Example request — “Use WingMates to find out why the face in my packaged game differs from the studio view. Start with a read-only inspection.”

The plugin supplies instructions and an optional local task ledger. It installs no Unreal or Blender extensions, does not contain a model, and makes no network calls itself. Bring your own engine, asset permissions and agent access. Check version-sensitive settings on duplicates.

## Maintain the guide

Every new build gets a journal update and a review of what both agents learned. Use `python tools/verify.py --build A23 --stage development` with the current tag and stage. After publishing, add `--live` to compare GitHub Pages with the reviewed site.

Use [AGENTS.md](AGENTS.md) for the publication boundary. Run `python tools/build.py` to regenerate the web data from reviewed editorial JSON and skill headers. Run `python tools/verify.py` and `python tools/test_board.py`. Serve `docs/` locally or open its index offline. GitHub Pages uses `main /docs`. The journal is a reviewed snapshot. No private tracker is synchronized automatically.

## Rights

The [MIT license](LICENSE) applies to original WingMates skill guides, scripts, plugin manifests and site code. The game, story world, names, editorial content, branding and screenshots are outside this grant. All six images are frames from Build 23 gameplay trials. Cinzel is distributed with its [SIL Open Font License](docs/assets/OFL.txt). WingMates is independent of the author, publishers, platform providers and engine vendors.

Watch the [two-agent workflow](https://www.youtube.com/watch?v=eUz0AhaVVbY) and [the flight to Tronjheim](https://www.youtube.com/watch?v=N-orBDEcN98) on [FedePhysics](https://www.youtube.com/@fedephysics8100).
