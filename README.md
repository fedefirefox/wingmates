# WingMates

> Let’s save tokens by sharing the assets we create with AI under CC BY-NC 4.0.

**WingMates on GitHub** brings together the [skills](plugins/wingmates/skills), [generators](generators) and [source code](TOOLKIT.md) behind our game.

[WingMates website](https://fedefirefox.github.io/wingmates/) · [Browse the full 3D catalogue](https://fedefirefox.github.io/wingmates/catalogue/) · [GitHub asset index](CATALOGUE.md) · [Free Hugging Face repository](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets) · [Play and support Wings of Alagaësia](https://fedefirefox96.itch.io/wings-of-alagaesia)

**[Query with AI](https://fedefirefox.github.io/wingmates/catalogue/query/)** · [All 1,997 files on GitHub](docs/catalogue/assets.csv) · [Parquet on Hugging Face](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/index/files.parquet) · [Python and DuckDB](CATALOGUE.md#query-with-ai) · [JSON by collection](https://fedefirefox.github.io/wingmates/catalogue/index.json)

Give your agent [the WingMates reading guide](https://fedefirefox.github.io/wingmates/llms.txt). Search textures, shaders, LODs and motion by file type or clip name. Each result includes a direct Hugging Face URL, a SHA-256 checksum and the WingMates [CC BY-NC 4.0 license](https://creativecommons.org/licenses/by-nc/4.0/).

Fly the [Blue](https://fedefirefox.github.io/wingmates/catalogue/?asset=blue-dragon), [Black](https://fedefirefox.github.io/wingmates/catalogue/?asset=black-dragon) and [Golden](https://fedefirefox.github.io/wingmates/catalogue/?asset=golden-dragon) dragons. Each has three LODs, 14 clips and embedded texture maps. [Explore the shaders, breathing and blinking controls](generators/README.md).

Explore **1,572 models across 46 collections** and **15 texture sets**. Try the [volcanic peaks](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-480), [village frames](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-039), [characters](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-013) and [dragon action packs](CATALOGUE.md#dragon-action-packs). The [asset guide](CATALOGUE.md#using-the-new-collections) explains how to fit the 223 edge overlays and switch between levels of detail.

WingMates artwork in the collection and the files under [generators/](generators) use [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit WingMates and indicate changes. Commercial use requires separate permission. [Scope and credits](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/LICENSE.md).

[Explore the interactive field guide](https://fedefirefox.github.io/wingmates/) · [Skill tree for agents](docs/tree.json) · [Start a team](plugins/wingmates/skills/guide/SKILL.md)

Build a game with two AI agents using the same 21 skills, 30 Python utilities and three C++17 headers. Start with a player action, divide the work, then test the result in a packaged game. The skill tree works across art styles and game worlds.

For a skyline that changes abruptly, start with the [continuous LOD guide](plugins/wingmates/skills/performance/references/continuous-lod.md). Check [where the image changes](plugins/wingmates/skills/performance/scripts/lod_steps.py) and [when the camera jolts](plugins/wingmates/skills/flight/scripts/camera_steps.py) separately.

**[Make and test a 3D asset](plugins/wingmates/skills/guide/references/asset-workflow.md)** · [See the sketches and motion studies](https://fedefirefox.github.io/wingmates/journal/flight/) · [Try the tools in the journal](https://fedefirefox.github.io/wingmates/journal/workshop/)

**[C++17 source and runnable example](cpp/README.md)** · [Python utilities](TOOLKIT.md) · [All 21 skills](plugins/wingmates/skills)

| C++ source | What to reuse |
|---|---|
| [chase.hpp](plugins/wingmates/skills/flight/scripts/chase.hpp) | A damped flight camera with bank, stunt and comfort controls |
| [atlas.hpp](plugins/wingmates/skills/terrain-water/scripts/atlas.hpp) | World coordinates, north-up map pins and zoom at the edges |
| [mouth.hpp](plugins/wingmates/skills/voice/scripts/mouth.hpp) | Four facial animation weights sampled from the audio clock |

These are header-only implementations. [Run the example](cpp/example.cpp) or review the [C++ regression tests](tools/test_motion.cpp). No Unreal installation is needed for either.

## Plan a game

- [Start a different game](plugins/wingmates/skills/guide/references/start.md) with a shared brief, a first playable route and a handoff template.
- [Browse the code library](TOOLKIT.md) for Blender and Unreal checks, facial shading, animation, flight, map projection, speech, profiling and package verification.
- [Choose a visual target](plugins/wingmates/skills/asset-intake/references/art-direction.md) for a blockout, a stylized finish or a realistic finish.
- [Check hair geometry, garment strain and complete wingbeats](TOOLKIT.md#check-a-moving-character) using numeric exports from your own rig.

**[Wings of Alagaësia](https://fedefirefox.github.io/wingmates/#case-study)** is an unofficial fan game built with these methods. [Play Build 23 free on Windows](https://fedefirefox96.itch.io/wings-of-alagaesia#download) or follow the [build journal](https://fedefirefox.github.io/wingmates/journal/). Choose the 7.7 GB download for Build 23. The earlier Build 22 remains available under the OLD_ label. Game files and third-party assets stay outside the plugin.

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

The plugin supplies instructions, an optional local task ledger and source files. It installs no Unreal or Blender extensions, contains no model and makes no network calls itself. Bring your own engine, asset permissions and agent access. Check version-sensitive settings on duplicates.

## Maintain the guide

The [Wings of Alagaësia journal](https://fedefirefox.github.io/wingmates/journal/) opens with the [21 skills](https://fedefirefox.github.io/wingmates/skills/) and six playable examples. Pick a clip to see the goal, how the team approached it and what they checked. [All stories](https://fedefirefox.github.io/wingmates/journal/#stories) groups the eight topics, each with its own page, close-ups and short gameplay recordings. Open [Faces](https://fedefirefox.github.io/wingmates/journal/faces/) for the expression tests, [Architecture](https://fedefirefox.github.io/wingmates/journal/architecture/) for the river town and library, or the [frame study](https://fedefirefox.github.io/wingmates/journal/frame-study/) to compare three passes over a mountain lake. Each clip plays on request. The build archive keeps its own search, stage filter and sort order.

Every build gets a journal update and a review of the solutions both agents used. Generalize each useful first-party script and include its test, or record the precise limitation privately. Use `python tools/verify.py --build A23 --stage playtest` with the current tag and stage. After publishing, add `--live` to compare GitHub Pages with the reviewed site.

Use [AGENTS.md](AGENTS.md) for the publication boundary. Edit the introduction in `editorial/index.html`, the story fragments under `editorial/journal/`, and the navigation and clip captions in `editorial/topics.json` and `editorial/showcase.json`. Run `python tools/build.py` to regenerate the homepage, topic pages, individual skill pages and web data from those sources and the skill guides. Run `python tools/verify.py` and `python tools/test_board.py`. Serve `docs/` locally or open its index offline. GitHub Pages uses `main /docs`. The journal is a reviewed snapshot. No private tracker is synchronized automatically.

## Rights

The [MIT license](LICENSE) applies to original WingMates skill guides, plugin scripts, C++ toolkit, plugin manifests and site code. The separately licensed artwork and generators above are excluded from this MIT grant. The game, story world, names, editorial content, branding, screenshots and gameplay footage are outside this grant. The images and silent clips in this issue come from Build 23 gameplay trials. Cinzel is distributed with its [SIL Open Font License](docs/assets/OFL.txt). WingMates is independent of the author, publishers, platform providers and engine vendors. See the game’s [player terms and credits](https://fedefirefox.github.io/wingmates/player-terms/) for Unreal Engine and third-party notices.

Watch the [two-agent workflow](https://www.youtube.com/watch?v=eUz0AhaVVbY) and [the flight to Tronjheim](https://www.youtube.com/watch?v=N-orBDEcN98) on [FedePhysics](https://www.youtube.com/@fedephysics8100).
