# WingMates asset index

[Browse the illustrated catalogue](https://fedefirefox.github.io/wingmates/catalogue/) · [Download on Hugging Face](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets) · [Generators and shader](generators) · [Skills](plugins/wingmates/skills) · [Play and support Wings of Alagaësia](https://fedefirefox96.itch.io/wings-of-alagaesia)

**[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)** covers WingMates contributions to the collection and the generators. Credit WingMates, link the source and license, and state your changes. Commercial use requires separate permission. [Read the scope and exclusions](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/LICENSE.md).

## Find 3D assets with an AI agent

[Agent instructions](https://fedefirefox.github.io/wingmates/llms.txt) · [JSON collection index](https://fedefirefox.github.io/wingmates/catalogue/index.json) · [Complete CSV on GitHub](docs/catalogue/assets.csv) · [Raw CSV](https://fedefirefox.github.io/wingmates/catalogue/assets.csv) · [Hugging Face files](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/tree/main)

The CSV lists 1,997 downloadable files, including all 1,951 GLBs. Each row includes the parent asset ID, file type, size, SHA-256 and direct Hugging Face URL. Preview images are linked from JSON and excluded from the file counts.

| File kind | Count | How to use it |
| --- | ---: | --- |
| `base` | 1,572 | Start here for a standalone model. |
| `lod` | 152 | Substitute for the matching base at a distance. |
| `edge` | 223 | Align over the matching base to add surface wear. |
| `rest` | 2 | Load a separate resting dragon. |
| `action` | 2 | Preview clips on the included rig. |
| `texture` | 40 | Group by asset ID to collect a full map set. |
| `shader` | 3 | Match the material to its dragon or edge texture sets. |
| `curve` | 3 | Match wingbeats and resting motion to the dragon IDs in `applies_to`. |

For a small context window, choose a collection in `index.json` and fetch one `pages[].url`. Each page has at most 32 records. Read `files[].kind` and `download_url` to select a file. For example, [Dragons](https://fedefirefox.github.io/wingmates/catalogue/data/dragons-01.json) includes named clips and [Village frames](https://fedefirefox.github.io/wingmates/catalogue/data/village-frames-01.json) includes fitted overlays. Use `catalogue_url` for attribution.

## Query with AI

[Search files and copy JSON](https://fedefirefox.github.io/wingmates/catalogue/query/) · [Parquet index](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/index/files.parquet) · [CSV](https://fedefirefox.github.io/wingmates/catalogue/assets.csv) · [Agent guide](https://fedefirefox.github.io/wingmates/llms.txt) · [JSON by collection](https://fedefirefox.github.io/wingmates/catalogue/index.json)

The WingMates file index has **1,997 rows** under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The default Hugging Face viewer covers 1,572 base models. Use the file index for variants and companion files. Credit WingMates, link the source and license, and indicate changes. Original CC0 inputs remain CC0. [License scope](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/LICENSE.md).

**Python** · Find Black Dragon, its LODs, its shader and motion. Split `applies_to` on `|` for exact matches. Check the SHA-256 after downloading.

```python
import csv
from urllib.request import urlopen

url = "https://fedefirefox.github.io/wingmates/catalogue/assets.csv"
with urlopen(url, timeout=30) as response:
    for r in csv.DictReader(line.decode("utf-8") for line in response):
        if "black-dragon" in r["applies_to"].split("|"):
            print(r["kind"], r["level"], r["download_url"], r["sha256"])
```

**DuckDB** · Save [files.parquet](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/index/files.parquet) in your working directory, then run this SQL.

```sql
SELECT asset_id, kind, level, motion, download_url, sha256
FROM read_parquet('files.parquet')
WHERE kind IN ('shader', 'action', 'curve')
   OR (kind = 'texture' AND texture_map = 'normal')
   OR (kind = 'lod' AND triangles < 150000)
ORDER BY kind, bytes;
```

Use `motion IS NOT NULL` in Parquet or a nonempty `motion` in CSV to include embedded clips and rest poses. Split `clips` on `|` for names. The two action packs include a Blue Dragon preview rig. Filter `kind = 'base'` for standalone models. `surface` and `rigged` describe the parent. Embedded maps stay in their GLB. [Extract dragon textures](https://github.com/fedefirefox/wingmates/blob/main/generators/dragon_maps.py).

To regenerate the Parquet index, run `python tools/build.py` from the repository root. With DuckDB installed, run `python tools/export_files.py files.parquet`. Add `--check` to compare an existing download with the CSV in both directions.

### Search without downloading any models

This Python example prints the three smallest base meshes matching “tower”. It works from any folder with Python 3, including without a GitHub checkout.

```python
import csv
from urllib.request import urlopen

with urlopen("https://fedefirefox.github.io/wingmates/catalogue/assets.csv", timeout=30) as response:
    rows = csv.DictReader(line.decode("utf-8") for line in response)
    towers = [r for r in rows if r["kind"] == "base" and "tower" in r["title"].lower()]
for row in sorted(towers, key=lambda r: int(r["bytes"]))[:3]:
    print(row["asset_id"], row["title"], row["download_url"], row["sha256"])
```

Use the same `asset_id` to find variants. Verify the SHA-256 after download. WingMates contributions require credit and noncommercial use under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Keep the source link and describe your changes. Check the [license scope](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/LICENSE.md) for third-party inputs.

Choose a title to see its preview, dimensions, materials, download links and SHA-256 digest. Use the collection headings to browse all 1,572 models and 15 texture sets here on GitHub.

- **Flight and resting dragons**. [Blue Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=blue-dragon) carries a saddle. [Black Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=black-dragon) and [Golden Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=golden-dragon) have different ringed spines and separate coiled poses with breathing and blinking. All three flight rigs feature 14 clips across three LODs, with embedded maps up to 4K. [Extract maps](generators/dragon_maps.py), [adjust the shader](generators/dragon-surface.hlsl) or [generate motion](generators/dragon_rest.py). [Download and import guide](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/dragon/README.md).
- **Ember study**. [Ember](https://fedefirefox.github.io/wingmates/catalogue/?asset=ember) includes 109 joints, 14 clips and three alternative mesh resolutions. Choose one LOD per viewing distance. Its [scale shader](generators/ember-grain.hlsl), [wing mask](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-wing) and [procedural wingbeat](generators/wingbeat.py) are separate resources. The base mesh and clips use CC0 sources by Daniel Gruginski and Grab3D. [Setup and credits](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/dragon/README.md).
- **Scenery**. Import GLBs in metres with Y up. The original 429 architectural and maritime meshes have UVs and vertex colours. Assign tiled surfaces to the material slots for closer shots. Port includes individual paving, road and stair sections.
- **Campsite**. Seven props include 1K texture maps. For close shots, match each material name to its full atlas. The atlases incorporate [Poly Haven CC0 inputs](https://polyhaven.com/license).
- **Textures**. [Read the channel guide](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/textures/README.md) before importing. Use linear sampling for normal, mask and packed data. [Generate new maps](generators/README.md).

The original CC0 inputs remain CC0. This collection excludes the game executable, engine, story characters and private game project.

## Using the new collections

Start with a [lily tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-183) to compare detail levels, a [barn frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-039) to try weathered edges or a [village smith](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-013) to build a crowd. Each entry links to its matching files and checksums. All GLBs use metres and Y up.

- **Landforms** include 713 cave sections, pools, cliffs and trail pieces. Preserve construction origins when joining sections. Frame the selection if it appears off screen.
- **Workshop** includes 363 buildings, furnishings, wharf sections and props. Use the named material slots to add surfaces.
- **Figures and studies** include 56 models. The forest stand-ins help with scale. The mounted studies show poses. Bring your own rig for animation.
- **Detail levels** include 152 lighter meshes across the library. Start with the main mesh as LOD0. Choose switch distances for your screen size. Test the silhouette against a moving camera.
- **Edge overlays** include 223 fitted meshes. Place the overlay at the main mesh’s transform and turn off collision. The material name ends in Stone, Wood or Iron. Pick that pair of maps and sample both as linear data. Repeat along U every four metres for stone and wood, two for iron. Convert signed V to 0–1 with `0.5 + 0.5 * V`. The mask stores coverage in red, half the light multiplier in green and roughness in blue. Use the separate normal map in tangent space. [HLSL example](https://github.com/fedefirefox/wingmates/blob/main/generators/edge-wear.hlsl).

WingMates made the procedural scenery, village components and character adaptations. The village frames omit scanned walls, props and other vendor parts. Add your own infill. The figures are static meshes with no engine skeleton. They use [MakeHuman](https://www.makehumancommunity.org/), [Quaternius](https://quaternius.com/) and [Poly Haven](https://polyhaven.com/) CC0 inputs. The mountain guardians use reshaped MakeHuman features. The throne platform uses a CC0 dragon head from Grab3D. The dragon studies are static prototypes. The two sets of wing plates need fitting and skinning before animation.

### Dragon action packs

Both downloads include the Blue Dragon at LOD2 so you can preview the actions immediately. Use the animation selector in your importer. To apply a clip to another compatible WingMates flight rig, match all 109 joints by name and keep the centimetre-to-metre parent. The resting dragons use a different setup.

- [Combat and flight at 60 fps](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/motion/dragon-combat.glb) includes Buffet, DiveHold, DiveIn, Pounce, PullOut, Snap, SwipeL, SwipeR, TailLash, TailSlam, TailWhip and Wingbeat.
- [Revised actions at 30 fps](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/motion/dragon-travel.glb) includes Bite, Claw, Fire, Fly, Land, Roar, Run, TailSweep, Takeoff and Walk. They adapt Daniel Gruginski’s CC0 motion. These ten names also occur in the standard flight set.

[Open the Blue Dragon in the catalogue](https://fedefirefox.github.io/wingmates/catalogue/?asset=blue-dragon).

## Contents

<details>
<summary>Textures (15)</summary>

- [Iron edge wear](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-edgeiron) | Coverage, brightness, roughness and tangent normal
- [Stone edge wear](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-edgestone) | Coverage, brightness, roughness and tangent normal
- [Wood edge wear](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-edgewood) | Coverage, brightness, roughness and tangent normal

- [Earth](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-earth) | BaseColor / Normal / Roughness
- [Iron](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-iron) | BaseColor / Normal / Roughness
- [Oak](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-oak) | BaseColor / Normal / Roughness
- [Plaster](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-plaster) | BaseColor / Normal / Roughness
- [Rock](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-rock) | BaseColor / Normal / Roughness
- [Slate](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-slate) | BaseColor / Normal / Roughness
- [Stone](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-stone) | BaseColor / Normal / Roughness
- [Camp Fire](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-campfire) | Colour / Normal / ORM
- [Camp Stores](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-campstores) | Colour / Normal / ORM
- [Camp Tent](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-camptent) | Colour / Normal / ORM
- [Camp Wood](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-campwood) | Colour / Normal / ORM
- [Wing vessel mask](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-wing) | veins

</details>

<details>
<summary>Dragons (4)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Blue Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=blue-dragon) | Creatures | 308,655 |
| [Black Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=black-dragon) | Creatures | 262,351 |
| [Golden Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=golden-dragon) | Creatures | 262,351 |
| [Ember dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=ember) | Creatures | 270,039 |

</details>

<details>
<summary>Harbour (11)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Cargo hulk](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-hulk) | Ships & boats | 5,006 |
| [Coastal cog](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-cog) | Ships & boats | 6,390 |
| [Cog under sail](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-cog-sail) | Ships & boats | 6,426 |
| [Customs house](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-customs) | Buildings | 6,963 |
| [Fish market arcade](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-fishloggia) | Buildings | 7,337 |
| [Granary](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-granary) | Buildings | 6,204 |
| [Lighthouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-lighthouse) | Buildings | 4,148 |
| [Merchant ship](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-merchant) | Ships & boats | 16,046 |
| [Quay platform](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-quayfloor) | Infrastructure | 20 |
| [Quay steps](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-quaystair) | Infrastructure | 204 |
| [Quay wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=harbour-quaywall) | Infrastructure | 660 |

</details>

<details>
<summary>Town (49)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Aqueduct](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-aqua) | Infrastructure | 686 |
| [Arcade a](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-arcade-a) | Buildings | 11,519 |
| [Arcade b](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-arcade-b) | Buildings | 12,668 |
| [Bell tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-bell) | Defences & towers | 7,997 |
| [Broad house A](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-broad-a) | Infrastructure | 6,112 |
| [Broad house B](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-broad-b) | Infrastructure | 6,369 |
| [Broad house C](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-broad-c) | Infrastructure | 5,784 |
| [Castle keep](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-keep) | Defences & towers | 18,065 |
| [Crown](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-crown) | Buildings | 32,702 |
| [Cwall](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-cwall) | Defences & towers | 789 |
| [Fountain](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-fountain) | Props | 962 |
| [Gabled house A](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-gabled-a) | Buildings | 4,302 |
| [Gabled house B](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-gabled-b) | Buildings | 5,243 |
| [Gabled house C](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-gabled-c) | Buildings | 4,456 |
| [Garden wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-gwall) | Defences & towers | 114 |
| [Garden wall DOOR](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-gwall-door) | Defences & towers | 192 |
| [Gatehouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-gate) | Defences & towers | 7,154 |
| [Great hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-hall) | Buildings | 82,160 |
| [High tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-htower) | Defences & towers | 3,332 |
| [Inner gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-igate) | Defences & towers | 16,372 |
| [Lamp](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-lamp) | Props | 264 |
| [Lighthouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-lighthouse) | Buildings | 7,753 |
| [Merchant residence A](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-rich-a) | Buildings | 10,517 |
| [Merchant residence B](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-rich-b) | Buildings | 10,551 |
| [Monument](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-monument) | Props | 992 |
| [Open HOUSE](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-open-house) | Buildings | 6,123 |
| [Ring paving INNER](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-pave-inner) | Infrastructure | 11,622 |
| [Ring paving MIDDLE](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-pave-middle) | Infrastructure | 8,278 |
| [Ring paving OUTER](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-pave-outer) | Infrastructure | 65,954 |
| [Round tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-ctower) | Defences & towers | 3,332 |
| [Square tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-stower) | Infrastructure | 10,742 |
| [Stalls](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-stalls) | Props | 1,524 |
| [Terrace](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-terrace) | Infrastructure | 77,430 |
| [Terraced houses A](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-row-a) | Infrastructure | 10,346 |
| [Terraced houses B](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-row-b) | Infrastructure | 10,397 |
| [Terraced houses C](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-row-c) | Infrastructure | 8,729 |
| [Terraced houses D](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-row-d) | Infrastructure | 9,376 |
| [Terraced houses E](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-row-e) | Infrastructure | 8,438 |
| [Timber house A](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-timber-a) | Buildings | 4,201 |
| [Timber house B](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-timber-b) | Buildings | 5,166 |
| [Timber house C](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-timber-c) | Buildings | 4,308 |
| [Wall tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-wtower) | Defences & towers | 1,642 |
| [Wing](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-wing) | Buildings | 11,614 |
| [Workshop A](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-work-a) | Buildings | 3,714 |
| [Workshop B](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-work-b) | Buildings | 3,587 |
| [Yard](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-yard) | Buildings | 1,506 |
| [Yard inner](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-yard-inner) | Buildings | 2,272 |
| [Yard middle](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-yard-middle) | Buildings | 1,760 |
| [Yard outer](https://fedefirefox.github.io/wingmates/catalogue/?asset=town-yard-outer) | Buildings | 19,984 |

</details>

<details>
<summary>Fortress (13)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Bridge pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-pier) | Infrastructure | 34,624 |
| [Castle keep](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-keep) | Defences & towers | 354,592 |
| [Cliff foundation](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-crag) | Defences & towers | 63,791 |
| [Curtain wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-wall16) | Defences & towers | 30,796 |
| [Gatehouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-gate) | Defences & towers | 21,728 |
| [Great hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-hall) | Buildings | 226,182 |
| [Landing perch](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-perch) | Defences & towers | 138,120 |
| [Parapet](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-parapet) | Defences & towers | 1,232 |
| [Roof spire](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-spire) | Defences & towers | 169,284 |
| [Stone deck](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-deck) | Buildings | 3,916 |
| [Timber house](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-house) | Buildings | 117,374 |
| [Wall bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-bay) | Defences & towers | 20,394 |
| [Watchtower](https://fedefirefox.github.io/wingmates/catalogue/?asset=fortress-tower) | Defences & towers | 128,754 |

</details>

<details>
<summary>Campsite (7)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Camp provisions](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-stores) | Camp & cloth | 5,956 |
| [Campfire](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-fire) | Camp & cloth | 6,650 |
| [Canvas tent](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-tent) | Camp & cloth | 8,490 |
| [Cooking spit](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-spit) | Camp & cloth | 2,588 |
| [Fallen log](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-log) | Camp & cloth | 1,552 |
| [Low shelter](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-tentlow) | Camp & cloth | 6,380 |
| [Wooden stakes](https://fedefirefox.github.io/wingmates/catalogue/?asset=campsite-stakes) | Camp & cloth | 3,004 |

</details>

<details>
<summary>Canal (29)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Bridge end](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-kend) | Infrastructure | 5,876 |
| [Canal arch A](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-kbay-a) | Infrastructure | 17,128 |
| [Canal arch B](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-kbay-b) | Infrastructure | 17,272 |
| [Canal house A](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-a) | Infrastructure | 13,528 |
| [Canal house B](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-b) | Infrastructure | 27,994 |
| [Canal house C](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-c) | Infrastructure | 15,776 |
| [Canal house D](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-d) | Infrastructure | 13,832 |
| [Canal house E](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-e) | Infrastructure | 22,846 |
| [Canal house F](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-f) | Infrastructure | 12,956 |
| [Canal house G](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-shouse-g) | Infrastructure | 28,516 |
| [Canal stairs](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-tstair) | Infrastructure | 3,706 |
| [Canal wall A](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-twall-a) | Infrastructure | 4,278 |
| [Canal wall B](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-twall-b) | Infrastructure | 3,806 |
| [Canal wall C](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-twall-c) | Infrastructure | 4,646 |
| [Canal wall O](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-twall-o) | Infrastructure | 4,102 |
| [Domed pavilion](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-kpav) | Buildings | 31,078 |
| [Kiosk](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-kiosk) | Buildings | 6,826 |
| [Quay post](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-spost) | Infrastructure | 1,584 |
| [Round bastion](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-tdrum) | Defences & towers | 4,352 |
| [Stone pillar](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-tpost) | Props | 3,476 |
| [Stone quay A](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-squay-a) | Infrastructure | 1,460 |
| [Stone quay B](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-squay-b) | Infrastructure | 1,590 |
| [Stone quay C](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-squay-c) | Infrastructure | 1,604 |
| [Vault end](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-vend) | Infrastructure | 1,666 |
| [Vault gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-vgate) | Infrastructure | 11,254 |
| [Vault pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-vpier) | Infrastructure | 3,440 |
| [Vaulted arch](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-vbay) | Infrastructure | 22,936 |
| [Water wheel](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-noria) | Infrastructure | 12,832 |
| [Weir](https://fedefirefox.github.io/wingmates/catalogue/?asset=canal-weir) | Infrastructure | 4,224 |

</details>

<details>
<summary>Pasture (14)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Awning](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-awning) | Camp & cloth | 25,064 |
| [Brush](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-brush) | Camp & cloth | 5,468 |
| [Brush pen](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-pen) | Camp & cloth | 35,618 |
| [Drying rack](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-rack) | Camp & cloth | 15,138 |
| [Four-mast tent](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-chief) | Camp & cloth | 125,570 |
| [Four-mast tent furnishings](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-chief-fit) | Camp & cloth | 58,600 |
| [Hearth](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-hearth) | Camp & cloth | 8,872 |
| [Long tent](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-long) | Camp & cloth | 43,816 |
| [Open shelter](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-shelter) | Camp & cloth | 11,132 |
| [Round felt tent](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-round) | Camp & cloth | 40,462 |
| [Round felt tent B](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-round-b) | Camp & cloth | 23,030 |
| [Screen](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-screen) | Camp & cloth | 8,304 |
| [Travel packs](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-packs) | Camp & cloth | 13,124 |
| [Well](https://fedefirefox.github.io/wingmates/catalogue/?asset=pasture-well) | Camp & cloth | 19,594 |

</details>

<details>
<summary>Lakeside (43)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Barge](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-barge) | Ships & boats | 3,468 |
| [Beacon](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-beacon) | Props | 14,886 |
| [Bridge gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-bridge-gate) | Infrastructure | 34,948 |
| [Bridge pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-bridge-pier) | Infrastructure | 1,724 |
| [Bridge ramp](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-bridge-ramp) | Infrastructure | 1,104 |
| [Bridge span](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-bridge-span) | Infrastructure | 3,654 |
| [Broad house 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-broad2) | Infrastructure | 12,789 |
| [Broad house 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-broad3) | Infrastructure | 15,418 |
| [Cargo](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-cargo) | Props | 1,500 |
| [Cellar](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-cellar) | Buildings | 2,704 |
| [Corner house 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-corner3) | Buildings | 13,840 |
| [Crane](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-crane) | Props | 5,694 |
| [Earthen house 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-mud2) | Buildings | 8,459 |
| [Earthen house 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-mud3) | Buildings | 11,034 |
| [Earthen tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-mudtower) | Defences & towers | 4,448 |
| [Earthen wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-mudwall) | Defences & towers | 1,270 |
| [Fish market](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-fishhall) | Buildings | 20,736 |
| [Fishing hut](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-hut) | Buildings | 4,084 |
| [Fishing hut 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-hut2) | Buildings | 3,768 |
| [Fishing nets](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-netrack) | Props | 2,224 |
| [Inn](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-inn) | Buildings | 23,069 |
| [Jetty deck 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-deck3) | Infrastructure | 514 |
| [Jetty deck 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-deck6) | Infrastructure | 506 |
| [Jetty deck 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-deck7) | Infrastructure | 542 |
| [Jetty deck 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-deck8) | Infrastructure | 546 |
| [Land gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-landgate) | Defences & towers | 13,164 |
| [Lantern](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-lantern) | Props | 438 |
| [Narrow house 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-narrow3) | Buildings | 11,988 |
| [Narrow house 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-narrow4) | Buildings | 15,732 |
| [Pier pilings](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-piles) | Infrastructure | 960 |
| [Raft](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-raft) | Ships & boats | 710 |
| [Rail](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-rail) | Buildings | 140 |
| [Shore stairs](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-landstair) | Infrastructure | 572 |
| [Skiff](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-skiff) | Ships & boats | 984 |
| [Stage](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-stage) | Buildings | 2,584 |
| [Steps](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-steps) | Infrastructure | 432 |
| [Terrace](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-terrace) | Infrastructure | 1,368 |
| [Terrace open](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-terrace-open) | Infrastructure | 1,148 |
| [Twin house 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-twin3) | Buildings | 14,994 |
| [Warehouse A](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-ware-a) | Buildings | 20,027 |
| [Warehouse B](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-ware-b) | Buildings | 19,005 |
| [Water gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-watergate) | Defences & towers | 16,614 |
| [Yard wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=lakeside-yardwall) | Defences & towers | 72 |

</details>

<details>
<summary>Port (211)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Bell tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bell) | Defences & towers | 4,094 |
| [Bell tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-campanile) | Defences & towers | 4,304 |
| [Breakwater 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole0) | Infrastructure | 844 |
| [Breakwater 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole1) | Infrastructure | 816 |
| [Breakwater 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole10) | Infrastructure | 884 |
| [Breakwater 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole11) | Infrastructure | 844 |
| [Breakwater 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole2) | Infrastructure | 884 |
| [Breakwater 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole3) | Infrastructure | 816 |
| [Breakwater 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole4) | Infrastructure | 816 |
| [Breakwater 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole5) | Infrastructure | 884 |
| [Breakwater 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole6) | Infrastructure | 816 |
| [Breakwater 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole7) | Infrastructure | 802 |
| [Breakwater 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole8) | Infrastructure | 790 |
| [Breakwater 9](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-mole9) | Infrastructure | 816 |
| [Broad house](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-broad) | Infrastructure | 3,484 |
| [Cargo hulk](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-hulk) | Ships & boats | 5,006 |
| [Cart road 0 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart0-0) | Infrastructure | 1,474 |
| [Cart road 1 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart1-0) | Infrastructure | 1,874 |
| [Cart road 10 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart10-0) | Infrastructure | 1,554 |
| [Cart road 11 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart11-0) | Infrastructure | 1,464 |
| [Cart road 12 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart12-0) | Infrastructure | 1,462 |
| [Cart road 13 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart13-0) | Infrastructure | 1,348 |
| [Cart road 14 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart14-0) | Infrastructure | 1,352 |
| [Cart road 15 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart15-0) | Infrastructure | 1,304 |
| [Cart road 16 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart16-0) | Infrastructure | 1,160 |
| [Cart road 2 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart2-0) | Infrastructure | 1,598 |
| [Cart road 3 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart3-0) | Infrastructure | 1,688 |
| [Cart road 4 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart4-0) | Infrastructure | 1,704 |
| [Cart road 5 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart5-0) | Infrastructure | 1,654 |
| [Cart road 6 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart6-0) | Infrastructure | 1,644 |
| [Cart road 7 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart7-0) | Infrastructure | 1,608 |
| [Cart road 8 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart8-0) | Infrastructure | 1,628 |
| [Cart road 9 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cart9-0) | Infrastructure | 1,668 |
| [Castle keep](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-keep) | Defences & towers | 5,760 |
| [Cellar 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cellar10) | Buildings | 624 |
| [Cellar 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cellar14) | Buildings | 814 |
| [Cellar 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cellar4) | Buildings | 244 |
| [Cellar 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cellar7) | Buildings | 434 |
| [Chain tower N](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-chaintower-n) | Defences & towers | 3,558 |
| [Chain tower S](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-chaintower-s) | Defences & towers | 3,254 |
| [Church](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-church) | Buildings | 2,390 |
| [Coastal cog](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cog) | Ships & boats | 6,390 |
| [Cog under sail](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-cog-sail) | Ships & boats | 6,426 |
| [Covered wet dock](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-wetdock) | Infrastructure | 2,090 |
| [Customs house](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-customs) | Buildings | 6,963 |
| [Dock foundation](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bed) | Infrastructure | 50 |
| [Dock wall 144](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-dockwall144) | Infrastructure | 20 |
| [Dock wall 95](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-dockwall95) | Infrastructure | 20 |
| [Fish market arcade](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-fishloggia) | Buildings | 7,337 |
| [Gabled house 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-gable4) | Buildings | 4,352 |
| [Gabled house 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-gable5) | Buildings | 5,692 |
| [Granary](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-granary) | Buildings | 6,204 |
| [Grand house](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-grand) | Buildings | 4,703 |
| [Harbour chain](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-chain) | Props | 4,096 |
| [High gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-hgate) | Defences & towers | 4,553 |
| [High wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-hwall) | Defences & towers | 256 |
| [Land gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-landgate) | Defences & towers | 4,551 |
| [Lighthouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-lighthouse) | Buildings | 4,148 |
| [Lodge](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-lodge) | Buildings | 5,572 |
| [Market square 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-square2) | Infrastructure | 474 |
| [Market square 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-square4) | Infrastructure | 490 |
| [Market square 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-square6) | Infrastructure | 474 |
| [Market square 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-square8) | Infrastructure | 378 |
| [Narrow townhouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-slim) | Buildings | 4,966 |
| [North bastion 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn1) | Defences & towers | 382 |
| [North bastion 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn2) | Defences & towers | 342 |
| [North bastion 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn3) | Defences & towers | 330 |
| [North bastion 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn4) | Defences & towers | 330 |
| [North bastion 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn5) | Defences & towers | 394 |
| [North bastion 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn6) | Defences & towers | 316 |
| [North bastion 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn7) | Defences & towers | 316 |
| [North bastion 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastionn8) | Defences & towers | 276 |
| [Plain townhouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-plain) | Buildings | 2,620 |
| [Quay paving 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay0) | Infrastructure | 512 |
| [Quay paving 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay1) | Infrastructure | 602 |
| [Quay paving 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay2) | Infrastructure | 672 |
| [Quay paving 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay3) | Infrastructure | 608 |
| [Quay paving 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay4) | Infrastructure | 568 |
| [Quay paving 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay5) | Infrastructure | 568 |
| [Quay paving 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay6) | Infrastructure | 510 |
| [Quay paving 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay7) | Infrastructure | 484 |
| [Quay paving 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay8) | Infrastructure | 524 |
| [Quay paving 9](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quay9) | Infrastructure | 548 |
| [Quay steps](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quaystair) | Infrastructure | 204 |
| [Quay wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quaywall) | Infrastructure | 658 |
| [Quayw](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-quayw) | Infrastructure | 426 |
| [Rubble](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-rubble) | Defences & towers | 1,672 |
| [Slip](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-slip) | Infrastructure | 620 |
| [South bastion 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions0) | Defences & towers | 216 |
| [South bastion 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions1) | Defences & towers | 282 |
| [South bastion 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions2) | Defences & towers | 282 |
| [South bastion 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions3) | Defences & towers | 256 |
| [South bastion 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions4) | Defences & towers | 268 |
| [South bastion 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions5) | Defences & towers | 256 |
| [South bastion 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions6) | Defences & towers | 216 |
| [South bastion 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions7) | Defences & towers | 216 |
| [South bastion 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-bastions8) | Defences & towers | 176 |
| [South breakwater 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-smole0) | Infrastructure | 438 |
| [South breakwater 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-smole1) | Infrastructure | 396 |
| [South quay paving 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southquay0) | Infrastructure | 536 |
| [South quay paving 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southquay1) | Infrastructure | 544 |
| [South quay paving 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southquay2) | Infrastructure | 272 |
| [South quay paving 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southquay3) | Infrastructure | 634 |
| [South quay paving 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southquay4) | Infrastructure | 678 |
| [South road 1 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-south1-0) | Infrastructure | 1,232 |
| [South road 1 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-south1-1) | Infrastructure | 1,250 |
| [South road 1 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-south1-2) | Infrastructure | 1,242 |
| [South road 2 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-south2-0) | Infrastructure | 1,170 |
| [South road 2 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-south2-1) | Infrastructure | 1,152 |
| [South road 2 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-south2-2) | Infrastructure | 1,170 |
| [South steps 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southsteps0) | Infrastructure | 940 |
| [South steps 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southsteps1) | Infrastructure | 1,012 |
| [South steps 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southsteps2) | Infrastructure | 500 |
| [South steps 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southsteps3) | Infrastructure | 524 |
| [South steps 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-southsteps4) | Infrastructure | 452 |
| [Stair footing 120](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stairfoot120) | Infrastructure | 8 |
| [Stair footing 330](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stairfoot330) | Infrastructure | 8 |
| [Stairway 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair0) | Infrastructure | 786 |
| [Stairway 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair1) | Infrastructure | 1,408 |
| [Stairway 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair2) | Infrastructure | 942 |
| [Stairway 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair3) | Infrastructure | 942 |
| [Stairway 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair4) | Infrastructure | 944 |
| [Stairway 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair5) | Infrastructure | 1,032 |
| [Stairway 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair6) | Infrastructure | 970 |
| [Stairway 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair7) | Infrastructure | 1,136 |
| [Stairway 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair8) | Infrastructure | 788 |
| [Stairway 9](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-stair9) | Infrastructure | 1,004 |
| [Steps 0 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-0) | Infrastructure | 1,576 |
| [Steps 0 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-1) | Infrastructure | 1,016 |
| [Steps 0 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-2) | Infrastructure | 1,042 |
| [Steps 0 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-3) | Infrastructure | 876 |
| [Steps 0 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-4) | Infrastructure | 800 |
| [Steps 0 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-5) | Infrastructure | 1,036 |
| [Steps 0 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-6) | Infrastructure | 1,132 |
| [Steps 0 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-7) | Infrastructure | 692 |
| [Steps 0 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps0-8) | Infrastructure | 928 |
| [Steps 1 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-0) | Infrastructure | 1,124 |
| [Steps 1 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-1) | Infrastructure | 1,068 |
| [Steps 1 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-2) | Infrastructure | 892 |
| [Steps 1 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-3) | Infrastructure | 1,012 |
| [Steps 1 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-4) | Infrastructure | 820 |
| [Steps 1 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-5) | Infrastructure | 920 |
| [Steps 1 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-6) | Infrastructure | 1,132 |
| [Steps 1 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-7) | Infrastructure | 836 |
| [Steps 1 8](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-steps1-8) | Infrastructure | 844 |
| [Street section 0 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street0-0) | Infrastructure | 1,200 |
| [Street section 0 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street0-1) | Infrastructure | 1,092 |
| [Street section 0 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street0-2) | Infrastructure | 1,090 |
| [Street section 0 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street0-3) | Infrastructure | 920 |
| [Street section 1 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street1-0) | Infrastructure | 992 |
| [Street section 1 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street1-1) | Infrastructure | 1,022 |
| [Street section 1 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street1-2) | Infrastructure | 976 |
| [Street section 1 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street1-3) | Infrastructure | 994 |
| [Street section 1 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street1-4) | Infrastructure | 990 |
| [Street section 1 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street1-5) | Infrastructure | 1,110 |
| [Street section 2 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street2-0) | Infrastructure | 984 |
| [Street section 2 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street2-1) | Infrastructure | 1,052 |
| [Street section 2 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street2-2) | Infrastructure | 956 |
| [Street section 2 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street2-3) | Infrastructure | 1,020 |
| [Street section 2 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street2-4) | Infrastructure | 1,114 |
| [Street section 3 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street3-0) | Infrastructure | 1,182 |
| [Street section 3 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street3-1) | Infrastructure | 1,114 |
| [Street section 3 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street3-2) | Infrastructure | 1,162 |
| [Street section 3 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street3-3) | Infrastructure | 1,026 |
| [Street section 3 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street3-4) | Infrastructure | 1,008 |
| [Street section 4 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street4-0) | Infrastructure | 1,156 |
| [Street section 4 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street4-1) | Infrastructure | 1,228 |
| [Street section 4 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street4-2) | Infrastructure | 1,012 |
| [Street section 4 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street4-3) | Infrastructure | 1,142 |
| [Street section 4 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street4-4) | Infrastructure | 1,204 |
| [Street section 5 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street5-0) | Infrastructure | 1,138 |
| [Street section 5 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street5-1) | Infrastructure | 1,092 |
| [Street section 5 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street5-2) | Infrastructure | 1,124 |
| [Street section 5 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street5-3) | Infrastructure | 1,178 |
| [Street section 5 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street5-4) | Infrastructure | 1,226 |
| [Street section 6 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street6-0) | Infrastructure | 1,064 |
| [Street section 6 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street6-1) | Infrastructure | 1,138 |
| [Street section 6 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street6-2) | Infrastructure | 1,124 |
| [Street section 6 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street6-3) | Infrastructure | 1,088 |
| [Street section 6 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street6-4) | Infrastructure | 1,030 |
| [Street section 7 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street7-0) | Infrastructure | 954 |
| [Street section 7 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street7-1) | Infrastructure | 1,002 |
| [Street section 7 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street7-2) | Infrastructure | 982 |
| [Street section 7 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street7-3) | Infrastructure | 998 |
| [Street section 7 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street7-4) | Infrastructure | 1,032 |
| [Street section 8 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street8-0) | Infrastructure | 1,084 |
| [Street section 8 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street8-1) | Infrastructure | 1,022 |
| [Street section 8 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street8-2) | Infrastructure | 1,094 |
| [Street section 8 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street8-3) | Infrastructure | 1,082 |
| [Street section 9 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street9-0) | Infrastructure | 720 |
| [Street section 9 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street9-1) | Infrastructure | 738 |
| [Street section 9 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street9-2) | Infrastructure | 710 |
| [Street section 9 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street9-3) | Infrastructure | 740 |
| [Street section 9 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-street9-4) | Infrastructure | 764 |
| [Terrace 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace0) | Infrastructure | 510 |
| [Terrace 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace1) | Infrastructure | 370 |
| [Terrace 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace2) | Infrastructure | 74 |
| [Terrace 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace3) | Infrastructure | 530 |
| [Terrace 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace4) | Infrastructure | 416 |
| [Terrace 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace5) | Infrastructure | 414 |
| [Terrace 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-terrace6) | Infrastructure | 382 |
| [Turret](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-turret) | Defences & towers | 1,918 |
| [Turret flat](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-turret-flat) | Defences & towers | 1,754 |
| [Valley steps](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-valleysteps) | Infrastructure | 692 |
| [Wall door](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-walldoor) | Defences & towers | 30 |
| [Wall steps](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-wallsteps) | Infrastructure | 410 |
| [Waterfront house A](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-ripa-a) | Buildings | 14,469 |
| [Waterfront house B](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-ripa-b) | Buildings | 13,604 |
| [Waterfront house C](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-ripa-c) | Buildings | 13,712 |
| [Well](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-well) | Props | 350 |
| [Wide house](https://fedefirefox.github.io/wingmates/catalogue/?asset=port-wide) | Buildings | 3,819 |

</details>

<details>
<summary>Citadel (14)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Barbican](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-barbican) | Defences & towers | 47,090 |
| [Bastion](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-bastion) | Defences & towers | 14,936 |
| [Broad house](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-broad) | Infrastructure | 21,750 |
| [Broken tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-broken) | Defences & towers | 25,454 |
| [Causeway](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-causeway) | Buildings | 400 |
| [Cliff foundation](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-crag) | Defences & towers | 5,322 |
| [Inn](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-inn) | Buildings | 35,232 |
| [Lamp](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-lamp) | Props | 636 |
| [Narrow house](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-narrow) | Buildings | 26,389 |
| [Rock needle](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-needle) | Props | 36,048 |
| [Roof spire](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-spire) | Defences & towers | 39,922 |
| [Temple](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-temple) | Buildings | 122,149 |
| [Wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-wall) | Defences & towers | 5,231 |
| [Yard](https://fedefirefox.github.io/wingmates/catalogue/?asset=citadel-yard) | Buildings | 6,566 |

</details>

<details>
<summary>River (28)</summary>

| Model | Category | Triangles |
| --- | --- | ---: |
| [Boom](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-boom) | Props | 1,036 |
| [Bridge abutment N](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gend-n) | Infrastructure | 8,452 |
| [Bridge abutment S](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gend-s) | Infrastructure | 3,994 |
| [Bridge arch 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gbay0) | Infrastructure | 19,644 |
| [Bridge arch 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gbay1) | Infrastructure | 19,644 |
| [Bridge arch 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gbay2) | Infrastructure | 19,380 |
| [Bridge arch 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gbay3) | Infrastructure | 19,160 |
| [Bridge arch 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gbay4) | Infrastructure | 18,676 |
| [Bridge pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gpier) | Infrastructure | 2,624 |
| [Bridge pier T](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gpier-t) | Infrastructure | 2,360 |
| [Bridge tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-gtower) | Infrastructure | 31,254 |
| [Broken arch](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-halfring) | Infrastructure | 5,692 |
| [Covered span A](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hbay-a) | Infrastructure | 10,388 |
| [Covered span O](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hbay-o) | Infrastructure | 11,836 |
| [High gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hgate) | Defences & towers | 7,700 |
| [High pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hpier) | Infrastructure | 1,576 |
| [High post](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hpost) | Infrastructure | 3,668 |
| [High wall A](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hwall-a) | Defences & towers | 4,482 |
| [High wall B](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hwall-b) | Defences & towers | 3,858 |
| [High wall C](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hwall-c) | Defences & towers | 4,630 |
| [Low post](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-lpost) | Infrastructure | 1,584 |
| [Low quay A](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-lquay-a) | Infrastructure | 1,416 |
| [Low quay B](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-lquay-b) | Infrastructure | 1,590 |
| [Low quay C](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-lquay-c) | Infrastructure | 1,560 |
| [Rider statue A](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-rider-a) | Props | 2,858 |
| [Rider statue B](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-rider-b) | Props | 2,858 |
| [Rider statue C](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-rider-c) | Props | 2,858 |
| [River stairs](https://fedefirefox.github.io/wingmates/catalogue/?asset=river-hstair) | Infrastructure | 3,706 |

</details>

## Bridges

The 13 great bridge parts make a ten-arch crossing. Coordinates below use the GLB axes in metres, with Y up. Start with every part at Y and Z zero. Keep the original pivot.

1. Place arches 1 through 5 at X = 8, 24, 40, 56 and 72.
2. Place piers 1 through 5 at X = 0, 16, 32, 48 and 64.
3. Repeat each positive X placement at its negative X position, turning each copy 180 degrees around Y. Keep just one middle pier.
4. Put both the gate approach and the gate tower at X = 80. Put the abutment at X = -80 and turn it 180 degrees around Y. The reference water level is Y = -1.62.

For a smaller crossing, use the freestanding footbridge or humpback bridge. The oak trestle bay repeats every eight metres.

| Model | Category | Triangles |
| --- | --- | ---: |
| [Great bridge arch 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-arch0) | Infrastructure | 9,412 |
| [Great bridge arch 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-arch1) | Infrastructure | 9,104 |
| [Great bridge arch 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-arch2) | Infrastructure | 8,752 |
| [Great bridge arch 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-arch3) | Infrastructure | 9,280 |
| [Great bridge arch 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-arch4) | Infrastructure | 8,928 |
| [Great bridge pier 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-pier0) | Infrastructure | 8,660 |
| [Great bridge pier 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-pier1) | Infrastructure | 7,856 |
| [Great bridge pier 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-pier2) | Infrastructure | 7,824 |
| [Great bridge pier 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-pier3) | Infrastructure | 5,656 |
| [Great bridge pier 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-pier4) | Infrastructure | 3,996 |
| [Bridge abutment](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-end) | Infrastructure | 1,704 |
| [Gate approach](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-gate-end) | Infrastructure | 2,468 |
| [Bridge gate tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-great-tower) | Infrastructure | 37,422 |
| [Oak trestle bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-bridge-bay) | Infrastructure | 7,560 |
| [Trestle approach](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-bridge-end) | Infrastructure | 13,012 |
| [Stone humpback bridge](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-bridge-stone) | Infrastructure | 28,774 |
| [Stone footbridge](https://fedefirefox.github.io/wingmates/catalogue/?asset=bridges-bridge-foot) | Infrastructure | 9,602 |

## Landscape, workshop and figure index

<details>
<summary>Ancient relics (34)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Crack A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-294) | Props | 268 |  |
| [Crack B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-295) | Props | 268 |  |
| [Crowned skull](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-300) | Props | 5,996 |  |
| [Dolmen](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-297) | Props | 656 |  |
| [Egg Stone](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-298) | Props | 4,048 |  |
| [Eye](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-299) | Props | 4,929 |  |
| [Menhir A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-301) | Props | 204 |  |
| [Menhir B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-302) | Props | 204 |  |
| [Menhir C](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-303) | Props | 204 |  |
| [Mesa](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-304) | Props | 12,858 |  |
| [Mound](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-305) | Props | 6,048 |  |
| [Pillar A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-306) | Props | 4,048 |  |
| [Pillar B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-307) | Props | 4,048 |  |
| [Pillar C](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-308) | Props | 4,048 |  |
| [Ribs](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-309) | Props | 2,620 |  |
| [Rock outcrop](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-296) | Props | 14,049 |  |
| [Shell Blue](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-310) | Props | 2,256 |  |
| [Shell Green](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-311) | Props | 2,256 |  |
| [Shell Red](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-312) | Props | 2,256 |  |
| [Skull pile](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-313) | Props | 28,930 |  |
| [Spears](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-314) | Props | 1,916 |  |
| [Standard](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-315) | Props | 6,866 |  |
| [Stonechips](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-316) | Props | 1,144 |  |
| [Stonelog](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-317) | Props | 1,568 |  |
| [Stonetree A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-318) | Props | 3,445 |  |
| [Stonetree B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-319) | Props | 3,037 |  |
| [Stonetree C](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-320) | Props | 3,853 |  |
| [Stonetree D](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-321) | Props | 2,385 |  |
| [Tomb](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-322) | Props | 464 |  |
| [Tor](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-323) | Props | 8,570 |  |
| [Tor Low](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-324) | Props | 5,142 |  |
| [Wild Stone](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-327) | Props | 244 |  |
| [Wildring](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-325) | Props | 3,628 |  |
| [Wildshard](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-326) | Props | 24 |  |

</details>

<details>
<summary>Arcades (1)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Arcade](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-034) | Buildings | 8,683 |  |

</details>

<details>
<summary>Camp ground (1)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Camp soil](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-328) | Buildings | 216 |  |

</details>

<details>
<summary>Cave fortress (26)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Altar 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-257) | Underground | 858 |  |
| [Ascending stairs](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-277) | Underground | 2,786 |  |
| [Bend](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-258) | Underground | 7,861 |  |
| [Bend 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-259) | Underground | 7,777 |  |
| [Bend 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-260) | Underground | 7,861 |  |
| [Bones](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-261) | Underground | 3,784 |  |
| [Bones 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-262) | Underground | 5,968 |  |
| [Burrow](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-263) | Underground | 7,777 |  |
| [Burrow 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-264) | Underground | 7,777 |  |
| [Burrow 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-265) | Underground | 7,777 |  |
| [Cage](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-266) | Underground | 1,486 |  |
| [Chimney](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-267) | Underground | 3,060 |  |
| [Crypt](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-280) | Underground | 702 |  |
| [Dead End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-268) | Underground | 2 |  |
| [Den](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-269) | Underground | 14,184 |  |
| [Eyrie](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-281) | Underground | 26,189 |  |
| [Grate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-270) | Underground | 764 |  |
| [Maw](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-271) | Underground | 2,107 |  |
| [Maw 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-272) | Underground | 2,107 |  |
| [Nest](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-273) | Underground | 22,658 |  |
| [Pool](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-274) | Underground | 1,808 |  |
| [Prison](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-275) | Underground | 10,460 |  |
| [Roost](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-276) | Underground | 3,584 |  |
| [Sill](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-282) | Underground | 898 |  |
| [Store](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-278) | Underground | 2,396 |  |
| [Throat](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-279) | Underground | 1,760 |  |

</details>

<details>
<summary>Cavern bridges (5)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Basin](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-358) | Buildings | 8,208 |  |
| [Rim](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-359) | Buildings | 9,856 |  |
| [Span](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-360) | Buildings | 5,312 |  |
| [Span End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-361) | Buildings | 352 |  |
| [Water](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-362) | Buildings | 3,180 |  |

</details>

<details>
<summary>Cliff galleries (16)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Cliff gallery 104](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-698) | Terrain | 49,134 | 4 LODs |
| [Cliff gallery 129](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-699) | Terrain | 27,720 | 4 LODs |
| [Cliff gallery 153](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-700) | Terrain | 29,274 | 4 LODs |
| [Cliff gallery 54](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-701) | Terrain | 48,370 | 4 LODs |
| [Cliff gallery 79](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-702) | Terrain | 34,058 | 4 LODs |
| [Cliff section 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-706) | Terrain | 43,974 | 4 LODs |
| [Cliff section 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-707) | Terrain | 42,578 | 4 LODs |
| [Cliff section 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-708) | Terrain | 46,068 | 4 LODs |
| [Cliff section 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-709) | Terrain | 46,068 | 4 LODs |
| [Cliff section 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-710) | Terrain | 46,068 | 4 LODs |
| [Cliff section 6](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-711) | Terrain | 48,860 | 4 LODs |
| [Cliff section 7](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-712) | Terrain | 48,860 | 4 LODs |
| [Gallery 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-703) | Terrain | 3,548 |  |
| [Gallery 5](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-704) | Terrain | 5,560 |  |
| [Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-697) | Terrain | 15,964 | 4 LODs |
| [Portal](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-705) | Terrain | 4,000 |  |

</details>

<details>
<summary>Cliffs (1)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Rock outcrop](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-713) | Terrain | 62,891 |  |

</details>

<details>
<summary>Dragon studies (4)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Dragon wing plates • broad](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-029) | Sculpture | 28,084 |  |
| [Dragon wing plates • fine](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-028) | Sculpture | 11,492 |  |
| [Mounted dragon study](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-026) | Sculpture | 56,406 |  |
| [Mounted dragon with swept wings](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-027) | Sculpture | 312,764 |  |

</details>

<details>
<summary>Farmstead (29)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Barrel](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-035) | Props | 1,092 |  |
| [Beacon](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-036) | Props | 2,064 | Edge overlay |
| [Boards](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-037) | Buildings | 704 | Edge overlay |
| [Butcher](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-058) | Buildings | 78,491 |  |
| [Cattle shed](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-038) | Buildings | 15,656 | Edge overlay |
| [Chopping block](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-039) | Buildings | 1,016 | Edge overlay |
| [Coop](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-040) | Buildings | 2,110 | Edge overlay |
| [Furrows](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-041) | Buildings | 2,880 |  |
| [Garden](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-042) | Buildings | 2,696 | Edge overlay |
| [Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-043) | Buildings | 594 | Edge overlay |
| [Haystack](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-044) | Buildings | 408 | Edge overlay |
| [Hives](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-045) | Buildings | 768 | Edge overlay |
| [House 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-059) | Buildings | 56,733 |  |
| [House 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-060) | Buildings | 79,003 |  |
| [House 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-061) | Buildings | 49,447 |  |
| [Inn](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-062) | Buildings | 102,323 |  |
| [Lookout](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-046) | Buildings | 6,774 | Edge overlay |
| [Rack](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-047) | Props | 1,100 | Edge overlay |
| [Rail A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-048) | Buildings | 604 | Edge overlay |
| [Rail B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-049) | Buildings | 604 | Edge overlay |
| [Rail Low](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-050) | Buildings | 496 | Edge overlay |
| [Smithy](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-063) | Buildings | 66,376 |  |
| [Trough](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-052) | Buildings | 222 | Edge overlay |
| [Vats](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-053) | Buildings | 1,822 | Edge overlay |
| [Wagon](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-054) | Buildings | 3,660 | Edge overlay |
| [Well](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-055) | Props | 6,044 | Edge overlay |
| [Wheat sheaves](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-051) | Buildings | 1,800 |  |
| [Woodpile](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-056) | Props | 5,582 | Edge overlay |
| [Woodshed](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-057) | Buildings | 13,866 | Edge overlay |

</details>

<details>
<summary>Fields (1)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Wheat patch](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-363) | Props | 120,284 |  |

</details>

<details>
<summary>Forest library (3)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Hut](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-179) | Buildings | 30,535 |  |
| [Library](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-180) | Buildings | 273,832 |  |
| [Shelves](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-181) | Buildings | 388,392 |  |

</details>

<details>
<summary>Forest stand-ins (9)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Beech](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-036) | Foliage | 3,712 |  |
| [Bush](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-035) | Foliage | 520 |  |
| [Dragon scale marker](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-038) | Scale references | 1,124 |  |
| [Fern](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-034) | Foliage | 224 |  |
| [Fir](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-033) | Foliage | 2,712 |  |
| [Human scale marker](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-037) | Scale references | 216 |  |
| [Redwood A](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-030) | Foliage | 12,756 |  |
| [Redwood B](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-031) | Foliage | 12,756 |  |
| [Redwood C](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-032) | Foliage | 12,756 |  |

</details>

<details>
<summary>Forest terraces (18)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Ascent](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-189) | Buildings | 6,238 |  |
| [Balustrade 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-190) | Buildings | 190 |  |
| [Balustrade 45](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-191) | Buildings | 678 |  |
| [Braid](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-193) | Buildings | 34,602 |  |
| [Branch hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-203) | Buildings | 515,338 |  |
| [Canopy](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-194) | Buildings | 11,422 |  |
| [Climb](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-195) | Buildings | 6,292 |  |
| [Cradle](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-196) | Buildings | 101,522 |  |
| [Elder](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-197) | Buildings | 79,378 |  |
| [Lantern tree](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-198) | Buildings | 6,092 |  |
| [Moon Pool](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-199) | Buildings | 10,397 |  |
| [Nave](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-200) | Buildings | 16,932 |  |
| [Nest](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-201) | Props | 14,424 |  |
| [Terrace](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-202) | Buildings | 14,096 |  |
| [Tree bough](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-192) | Buildings | 13,464 |  |
| [Vine](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-204) | Buildings | 9,420 |  |
| [Wing](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-205) | Buildings | 18,748 |  |
| [Wing door](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-206) | Buildings | 19,698 |  |

</details>

<details>
<summary>Giant roots (2)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Ancient tree](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-663) | Terrain | 60,494 |  |
| [Hollow](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-662) | Terrain | 484 |  |

</details>

<details>
<summary>Grotto details (24)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Crack](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-357) | Props | 129,370 |  |
| [Crystal cluster 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-365) | Props | 234 |  |
| [Crystal cluster 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-366) | Props | 396 |  |
| [Crystal cluster 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-367) | Props | 216 |  |
| [Crystal cluster 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-368) | Props | 432 |  |
| [Curtain 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-358) | Props | 1,892 |  |
| [Curtain 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-359) | Props | 1,892 |  |
| [Dark stone throne](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-356) | Props | 836 |  |
| [Day](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-360) | Props | 48 |  |
| [Drip 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-361) | Props | 6,750 |  |
| [Drip 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-362) | Props | 10,500 |  |
| [Drip 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-363) | Props | 4,500 |  |
| [Drip 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-364) | Props | 13,500 |  |
| [Mouth](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-369) | Props | 230,954 |  |
| [Mushroom 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-370) | Props | 7,208 |  |
| [Mushroom 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-371) | Props | 3,819 |  |
| [Mushroom 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-372) | Props | 5,032 |  |
| [Mushroom 3](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-373) | Props | 5,782 |  |
| [Plinth](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-374) | Props | 88 |  |
| [Sky](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-375) | Props | 48 |  |
| [Stone stand 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-376) | Props | 3,750 |  |
| [Stone stand 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-377) | Props | 5,250 |  |
| [Stone stand 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-378) | Props | 6,750 |  |
| [Tomb](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-379) | Props | 528 |  |

</details>

<details>
<summary>Keep interiors (5)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Attic](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-241) | Buildings | 2,460 |  |
| [Chamber](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-242) | Buildings | 22,712 |  |
| [Hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-244) | Buildings | 18,070 |  |
| [Keep](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-243) | Buildings | 24,042 |  |
| [Library](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-245) | Buildings | 34,488 |  |

</details>

<details>
<summary>Lake houses (5)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Bridge Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-283) | Buildings | 34,948 |  |
| [Inn](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-284) | Buildings | 23,069 |  |
| [Land Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-285) | Buildings | 13,164 |  |
| [Mudtower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-286) | Buildings | 4,448 |  |
| [Narrow 4](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-287) | Buildings | 15,732 |  |

</details>

<details>
<summary>Log houses (17)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Butcher](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-001) | Buildings | 78,491 |  |
| [House 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-002) | Buildings | 63,527 |  |
| [House 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-003) | Buildings | 79,789 |  |
| [House 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-004) | Buildings | 61,279 |  |
| [House 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-005) | Buildings | 74,717 |  |
| [House 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-006) | Buildings | 66,709 |  |
| [House 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-007) | Buildings | 87,831 |  |
| [House 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-008) | Buildings | 58,061 |  |
| [House 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-009) | Buildings | 61,089 |  |
| [House 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-010) | Buildings | 80,611 |  |
| [House 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-011) | Buildings | 59,741 |  |
| [House 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-012) | Buildings | 64,359 |  |
| [House 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-013) | Buildings | 72,457 |  |
| [House 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-014) | Buildings | 50,531 |  |
| [House 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-015) | Buildings | 61,000 |  |
| [Inn](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-016) | Buildings | 102,323 |  |
| [Smithy](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-017) | Buildings | 66,376 |  |

</details>

<details>
<summary>Mountain chambers (204)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Chamber A / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-001) | Terrain | 81 |  |
| [Chamber A / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-002) | Terrain | 9,876 |  |
| [Chamber A / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-013) | Terrain | 6,639 |  |
| [Chamber A / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-024) | Terrain | 9,299 |  |
| [Chamber A / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-030) | Terrain | 5,157 |  |
| [Chamber A / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-031) | Terrain | 8,078 |  |
| [Chamber A / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-032) | Terrain | 455 |  |
| [Chamber A / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-033) | Terrain | 7,309 |  |
| [Chamber A / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-034) | Terrain | 10,628 |  |
| [Chamber A / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-035) | Terrain | 3,665 |  |
| [Chamber A / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-003) | Terrain | 6,415 |  |
| [Chamber A / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-004) | Terrain | 12,413 |  |
| [Chamber A / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-005) | Terrain | 7,395 |  |
| [Chamber A / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-006) | Terrain | 8,327 |  |
| [Chamber A / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-007) | Terrain | 6,788 |  |
| [Chamber A / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-008) | Terrain | 577 |  |
| [Chamber A / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-009) | Terrain | 2,182 |  |
| [Chamber A / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-010) | Terrain | 4,126 |  |
| [Chamber A / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-011) | Terrain | 7,878 |  |
| [Chamber A / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-012) | Terrain | 6,136 |  |
| [Chamber A / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-014) | Terrain | 592 |  |
| [Chamber A / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-015) | Terrain | 2,022 |  |
| [Chamber A / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-016) | Terrain | 9,661 |  |
| [Chamber A / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-017) | Terrain | 17,419 |  |
| [Chamber A / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-018) | Terrain | 14,827 |  |
| [Chamber A / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-019) | Terrain | 2,979 |  |
| [Chamber A / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-020) | Terrain | 3,030 |  |
| [Chamber A / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-021) | Terrain | 8,399 |  |
| [Chamber A / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-022) | Terrain | 17,202 |  |
| [Chamber A / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-023) | Terrain | 11,550 |  |
| [Chamber A / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-025) | Terrain | 1,198 |  |
| [Chamber A / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-026) | Terrain | 2,185 |  |
| [Chamber A / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-027) | Terrain | 4,992 |  |
| [Chamber A / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-028) | Terrain | 4,541 |  |
| [Chamber A / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-029) | Terrain | 916 |  |
| [Chamber B / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-036) | Terrain | 5,399 |  |
| [Chamber B / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-037) | Terrain | 14,631 |  |
| [Chamber B / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-048) | Terrain | 972 |  |
| [Chamber B / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-059) | Terrain | 6 |  |
| [Chamber B / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-066) | Terrain | 9,807 |  |
| [Chamber B / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-067) | Terrain | 2,223 |  |
| [Chamber B / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-068) | Terrain | 7,935 |  |
| [Chamber B / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-069) | Terrain | 12,629 |  |
| [Chamber B / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-070) | Terrain | 3,141 |  |
| [Chamber B / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-071) | Terrain | 5,132 |  |
| [Chamber B / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-038) | Terrain | 10,588 |  |
| [Chamber B / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-039) | Terrain | 7,354 |  |
| [Chamber B / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-040) | Terrain | 8,935 |  |
| [Chamber B / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-041) | Terrain | 638 |  |
| [Chamber B / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-042) | Terrain | 9,402 |  |
| [Chamber B / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-043) | Terrain | 5,937 |  |
| [Chamber B / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-044) | Terrain | 5,041 |  |
| [Chamber B / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-045) | Terrain | 13,367 |  |
| [Chamber B / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-046) | Terrain | 2,096 |  |
| [Chamber B / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-047) | Terrain | 128 |  |
| [Chamber B / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-049) | Terrain | 1,517 |  |
| [Chamber B / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-050) | Terrain | 2,165 |  |
| [Chamber B / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-051) | Terrain | 9,260 |  |
| [Chamber B / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-052) | Terrain | 1,111 |  |
| [Chamber B / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-053) | Terrain | 1,543 |  |
| [Chamber B / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-054) | Terrain | 12,954 |  |
| [Chamber B / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-055) | Terrain | 9,118 |  |
| [Chamber B / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-056) | Terrain | 10,061 |  |
| [Chamber B / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-057) | Terrain | 558 |  |
| [Chamber B / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-058) | Terrain | 374 |  |
| [Chamber B / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-060) | Terrain | 8,290 |  |
| [Chamber B / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-061) | Terrain | 13,889 |  |
| [Chamber B / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-062) | Terrain | 6,295 |  |
| [Chamber B / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-063) | Terrain | 60 |  |
| [Chamber B / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-064) | Terrain | 43 |  |
| [Chamber B / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-065) | Terrain | 2,842 |  |
| [Chamber C / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-380) | Terrain | 8,550 |  |
| [Chamber C / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-381) | Terrain | 6,854 |  |
| [Chamber C / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-392) | Terrain | 6,339 |  |
| [Chamber C / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-403) | Terrain | 6,893 |  |
| [Chamber C / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-413) | Terrain | 9,213 |  |
| [Chamber C / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-414) | Terrain | 2,103 |  |
| [Chamber C / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-415) | Terrain | 9,669 |  |
| [Chamber C / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-416) | Terrain | 686 |  |
| [Chamber C / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-417) | Terrain | 7,775 |  |
| [Chamber C / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-418) | Terrain | 2,789 |  |
| [Chamber C / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-382) | Terrain | 7,176 |  |
| [Chamber C / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-383) | Terrain | 6,326 |  |
| [Chamber C / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-384) | Terrain | 5,323 |  |
| [Chamber C / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-385) | Terrain | 27 |  |
| [Chamber C / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-386) | Terrain | 7,749 |  |
| [Chamber C / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-387) | Terrain | 8,237 |  |
| [Chamber C / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-388) | Terrain | 7,873 |  |
| [Chamber C / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-389) | Terrain | 2,467 |  |
| [Chamber C / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-390) | Terrain | 4,804 |  |
| [Chamber C / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-391) | Terrain | 17,123 |  |
| [Chamber C / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-393) | Terrain | 15,448 |  |
| [Chamber C / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-394) | Terrain | 9,342 |  |
| [Chamber C / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-395) | Terrain | 6,621 |  |
| [Chamber C / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-396) | Terrain | 20 |  |
| [Chamber C / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-397) | Terrain | 7,924 |  |
| [Chamber C / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-398) | Terrain | 18,121 |  |
| [Chamber C / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-399) | Terrain | 15,538 |  |
| [Chamber C / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-400) | Terrain | 8,049 |  |
| [Chamber C / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-401) | Terrain | 10,548 |  |
| [Chamber C / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-402) | Terrain | 452 |  |
| [Chamber C / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-404) | Terrain | 574 |  |
| [Chamber C / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-405) | Terrain | 4,994 |  |
| [Chamber C / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-406) | Terrain | 5,672 |  |
| [Chamber C / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-407) | Terrain | 8,237 |  |
| [Chamber C / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-408) | Terrain | 8,057 |  |
| [Chamber C / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-409) | Terrain | 1,229 |  |
| [Chamber C / 37](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-410) | Terrain | 2,907 |  |
| [Chamber C / 38](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-411) | Terrain | 4,709 |  |
| [Chamber C / 39](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-412) | Terrain | 320 |  |
| [Chamber D / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-419) | Terrain | 6,354 |  |
| [Chamber D / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-420) | Terrain | 9,190 |  |
| [Chamber D / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-431) | Terrain | 9,610 |  |
| [Chamber D / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-442) | Terrain | 8,961 |  |
| [Chamber D / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-447) | Terrain | 6,798 |  |
| [Chamber D / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-448) | Terrain | 563 |  |
| [Chamber D / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-449) | Terrain | 10,066 |  |
| [Chamber D / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-450) | Terrain | 7,242 |  |
| [Chamber D / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-451) | Terrain | 9,350 |  |
| [Chamber D / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-452) | Terrain | 2,644 |  |
| [Chamber D / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-421) | Terrain | 7,704 |  |
| [Chamber D / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-422) | Terrain | 6,108 |  |
| [Chamber D / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-423) | Terrain | 3,128 |  |
| [Chamber D / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-424) | Terrain | 8,000 |  |
| [Chamber D / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-425) | Terrain | 8,748 |  |
| [Chamber D / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-426) | Terrain | 9,133 |  |
| [Chamber D / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-427) | Terrain | 6,778 |  |
| [Chamber D / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-428) | Terrain | 301 |  |
| [Chamber D / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-429) | Terrain | 4,925 |  |
| [Chamber D / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-430) | Terrain | 1,626 |  |
| [Chamber D / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-432) | Terrain | 4,426 |  |
| [Chamber D / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-433) | Terrain | 15,328 |  |
| [Chamber D / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-434) | Terrain | 7,070 |  |
| [Chamber D / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-435) | Terrain | 3,269 |  |
| [Chamber D / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-436) | Terrain | 26,841 |  |
| [Chamber D / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-437) | Terrain | 25,276 |  |
| [Chamber D / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-438) | Terrain | 5,898 |  |
| [Chamber D / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-439) | Terrain | 3,280 |  |
| [Chamber D / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-440) | Terrain | 13,234 |  |
| [Chamber D / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-441) | Terrain | 6,173 |  |
| [Chamber D / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-443) | Terrain | 1,001 |  |
| [Chamber D / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-444) | Terrain | 1,415 |  |
| [Chamber D / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-445) | Terrain | 4,102 |  |
| [Chamber D / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-446) | Terrain | 407 |  |
| [Chamber E / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-453) | Terrain | 8,782 |  |
| [Chamber E / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-454) | Terrain | 6,726 |  |
| [Chamber E / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-465) | Terrain | 8,839 |  |
| [Chamber E / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-473) | Terrain | 2,863 |  |
| [Chamber E / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-474) | Terrain | 6,620 |  |
| [Chamber E / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-475) | Terrain | 6,453 |  |
| [Chamber E / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-476) | Terrain | 9,428 |  |
| [Chamber E / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-477) | Terrain | 3,518 |  |
| [Chamber E / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-478) | Terrain | 5,814 |  |
| [Chamber E / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-479) | Terrain | 2,573 |  |
| [Chamber E / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-455) | Terrain | 6,874 |  |
| [Chamber E / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-456) | Terrain | 5,959 |  |
| [Chamber E / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-457) | Terrain | 7,215 |  |
| [Chamber E / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-458) | Terrain | 11,350 |  |
| [Chamber E / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-459) | Terrain | 11,702 |  |
| [Chamber E / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-460) | Terrain | 886 |  |
| [Chamber E / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-461) | Terrain | 11,428 |  |
| [Chamber E / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-462) | Terrain | 10,790 |  |
| [Chamber E / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-463) | Terrain | 12,660 |  |
| [Chamber E / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-464) | Terrain | 5,901 |  |
| [Chamber E / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-466) | Terrain | 11,224 |  |
| [Chamber E / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-467) | Terrain | 11,703 |  |
| [Chamber E / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-468) | Terrain | 11,801 |  |
| [Chamber E / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-469) | Terrain | 4,540 |  |
| [Chamber E / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-470) | Terrain | 1,378 |  |
| [Chamber E / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-471) | Terrain | 6,352 |  |
| [Chamber E / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-472) | Terrain | 3,714 |  |
| [Chamber F / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-664) | Terrain | 5 |  |
| [Chamber F / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-665) | Terrain | 4,109 |  |
| [Chamber F / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-676) | Terrain | 5,204 |  |
| [Chamber F / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-687) | Terrain | 11,588 |  |
| [Chamber F / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-691) | Terrain | 9,527 |  |
| [Chamber F / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-692) | Terrain | 10,782 |  |
| [Chamber F / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-693) | Terrain | 3,257 |  |
| [Chamber F / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-694) | Terrain | 6,038 |  |
| [Chamber F / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-695) | Terrain | 4,798 |  |
| [Chamber F / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-696) | Terrain | 9,764 |  |
| [Chamber F / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-666) | Terrain | 8,093 |  |
| [Chamber F / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-667) | Terrain | 7,700 |  |
| [Chamber F / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-668) | Terrain | 1,346 |  |
| [Chamber F / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-669) | Terrain | 7,385 |  |
| [Chamber F / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-670) | Terrain | 7,407 |  |
| [Chamber F / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-671) | Terrain | 7,524 |  |
| [Chamber F / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-672) | Terrain | 8,966 |  |
| [Chamber F / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-673) | Terrain | 43 |  |
| [Chamber F / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-674) | Terrain | 370 |  |
| [Chamber F / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-675) | Terrain | 12 |  |
| [Chamber F / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-677) | Terrain | 4,801 |  |
| [Chamber F / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-678) | Terrain | 10,525 |  |
| [Chamber F / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-679) | Terrain | 9,378 |  |
| [Chamber F / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-680) | Terrain | 4,607 |  |
| [Chamber F / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-681) | Terrain | 696 |  |
| [Chamber F / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-682) | Terrain | 7,542 |  |
| [Chamber F / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-683) | Terrain | 9,030 |  |
| [Chamber F / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-684) | Terrain | 10,460 |  |
| [Chamber F / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-685) | Terrain | 7,015 |  |
| [Chamber F / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-686) | Terrain | 1,989 |  |
| [Chamber F / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-688) | Terrain | 8,649 |  |
| [Chamber F / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-689) | Terrain | 7,568 |  |
| [Chamber F / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-690) | Terrain | 3,379 |  |

</details>

<details>
<summary>Mountain city (55)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Arcade](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-126) | Buildings | 5,222 | Edge overlay |
| [Bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-127) | Buildings | 12,124 | Edge overlay |
| [Beacon](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-128) | Props | 452 | Edge overlay |
| [Black door](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-129) | Buildings | 2,102 | Edge overlay |
| [Brazier](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-130) | Props | 1,003 | Edge overlay |
| [Carts](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-131) | Props | 12,452 | Edge overlay |
| [Cavern 0](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-132) | Buildings | 76,812 |  |
| [Cavern 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-133) | Buildings | 76,812 |  |
| [Cavern 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-134) | Buildings | 76,812 |  |
| [Cavern Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-135) | Buildings | 76,500 |  |
| [Cavern Way](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-136) | Buildings | 76,254 |  |
| [City gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-137) | Buildings | 53,282 | Edge overlay |
| [Cliff gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-138) | Buildings | 8,685 |  |
| [Court](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-139) | Buildings | 3,512 |  |
| [Court Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-140) | Buildings | 6,784 |  |
| [Crown Spire](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-142) | Buildings | 16,304 | Edge overlay |
| [Decks](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-143) | Buildings | 972 |  |
| [Fin](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-144) | Buildings | 1,420 |  |
| [Flight](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-145) | Buildings | 8,642 | Edge overlay |
| [Forge](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-146) | Buildings | 16,851 | Edge overlay |
| [Furnace](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-147) | Buildings | 8,908 | Edge overlay |
| [Gemstone lantern](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-152) | Buildings | 3,044 | Edge overlay |
| [Griffin](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-148) | Buildings | 33,692 |  |
| [Hold](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-149) | Buildings | 8,410 | Edge overlay |
| [House](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-150) | Buildings | 17,099 | Edge overlay |
| [Icicles](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-151) | Buildings | 3,224 |  |
| [Lamp Amethyst](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-153) | Props | 226 | Edge overlay |
| [Ledge](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-154) | Buildings | 1,160 | Edge overlay |
| [Long hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-155) | Buildings | 43,671 | Edge overlay |
| [Mountain](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-156) | Buildings | 146,521 |  |
| [Mountain guardian 1](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-024) | Sculpture | 25,566 | Edge overlay |
| [Mountain guardian 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-025) | Sculpture | 25,263 | Edge overlay |
| [Niche](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-157) | Buildings | 4,260 | Edge overlay |
| [Outer Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-158) | Buildings | 38,182 | Edge overlay |
| [Pave](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-159) | Buildings | 1,374 | Edge overlay |
| [Pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-160) | Buildings | 2,391 | Edge overlay |
| [Rib](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-161) | Buildings | 12,936 | Edge overlay |
| [Road End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-162) | Buildings | 4,654 | Edge overlay |
| [Rock outcrop](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-141) | Buildings | 9,010 |  |
| [Rose](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-163) | Buildings | 23,961 |  |
| [Terrace](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-164) | Buildings | 11,748 | Edge overlay |
| [Throne](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-165) | Props | 17,066 | Edge overlay |
| [Tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-166) | Buildings | 21,081 | Edge overlay |
| [Vault arch](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-167) | Buildings | 72,360 |  |
| [Wall Niche](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-169) | Buildings | 4,344 | Edge overlay |
| [Wall Open](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-170) | Buildings | 4,636 | Edge overlay |
| [Wall bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-168) | Buildings | 5,208 | Edge overlay |
| [Wayin](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-171) | Buildings | 13,028 | Edge overlay |
| [White Bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-172) | Buildings | 5,222 | Edge overlay |
| [White Decks](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-174) | Buildings | 2,270 |  |
| [White Niche](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-175) | Buildings | 4,316 |  |
| [White Open](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-176) | Buildings | 4,636 | Edge overlay |
| [White Pier](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-177) | Buildings | 2,391 |  |
| [White Stair](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-178) | Buildings | 9,504 | Edge overlay |
| [White court gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-173) | Buildings | 6,784 | Edge overlay |

</details>

<details>
<summary>Mountain trails (162)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Trail A / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-500) | Terrain | 17,278 |  |
| [Trail A / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-501) | Terrain | 19,248 |  |
| [Trail A / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-502) | Terrain | 29,466 |  |
| [Trail A / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-503) | Terrain | 30,528 |  |
| [Trail A / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-504) | Terrain | 46,506 |  |
| [Trail A / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-505) | Terrain | 40,048 |  |
| [Trail A / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-506) | Terrain | 40,970 |  |
| [Trail A / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-507) | Terrain | 20,550 |  |
| [Trail A / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-508) | Terrain | 22,310 |  |
| [Trail A / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-509) | Terrain | 16,770 |  |
| [Trail A / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-510) | Terrain | 91,954 |  |
| [Trail A / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-511) | Terrain | 42,220 |  |
| [Trail A / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-512) | Terrain | 8,360 |  |
| [Trail B / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-513) | Terrain | 16,654 |  |
| [Trail B / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-514) | Terrain | 10,826 |  |
| [Trail B / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-515) | Terrain | 18,506 |  |
| [Trail B / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-516) | Terrain | 11,386 |  |
| [Trail B / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-517) | Terrain | 19,146 |  |
| [Trail B / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-518) | Terrain | 21,546 |  |
| [Trail B / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-519) | Terrain | 20,906 |  |
| [Trail B / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-520) | Terrain | 22,666 |  |
| [Trail B / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-521) | Terrain | 28,586 |  |
| [Trail B / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-522) | Terrain | 15,626 |  |
| [Trail B / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-523) | Terrain | 18,586 |  |
| [Trail B / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-524) | Terrain | 34,986 |  |
| [Trail B / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-525) | Terrain | 49,786 |  |
| [Trail B / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-526) | Terrain | 28,186 |  |
| [Trail B / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-527) | Terrain | 29,146 |  |
| [Trail B / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-528) | Terrain | 66,106 |  |
| [Trail B / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-529) | Terrain | 89,930 |  |
| [Trail B / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-530) | Terrain | 40,130 |  |
| [Trail B / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-531) | Terrain | 11,976 |  |
| [Trail B / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-532) | Terrain | 31,364 |  |
| [Trail B / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-533) | Terrain | 27,146 |  |
| [Trail B / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-534) | Terrain | 60,900 |  |
| [Trail B / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-535) | Terrain | 7,380 |  |
| [Trail B / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-536) | Terrain | 7,580 |  |
| [Trail B / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-537) | Terrain | 53,284 |  |
| [Trail B / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-538) | Terrain | 100,026 |  |
| [Trail B / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-539) | Terrain | 63,444 |  |
| [Trail B / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-540) | Terrain | 68,324 |  |
| [Trail C / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-541) | Terrain | 13,192 |  |
| [Trail C / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-542) | Terrain | 11,706 |  |
| [Trail C / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-543) | Terrain | 18,638 |  |
| [Trail C / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-544) | Terrain | 15,052 |  |
| [Trail C / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-545) | Terrain | 22,826 |  |
| [Trail C / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-546) | Terrain | 27,386 |  |
| [Trail C / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-547) | Terrain | 24,324 |  |
| [Trail C / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-548) | Terrain | 27,546 |  |
| [Trail C / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-549) | Terrain | 15,300 |  |
| [Trail C / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-550) | Terrain | 22,986 |  |
| [Trail C / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-551) | Terrain | 18,986 |  |
| [Trail C / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-552) | Terrain | 25,604 |  |
| [Trail C / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-553) | Terrain | 25,130 |  |
| [Trail C / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-554) | Terrain | 21,888 |  |
| [Trail C / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-555) | Terrain | 23,146 |  |
| [Trail C / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-556) | Terrain | 30,688 |  |
| [Trail C / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-557) | Terrain | 30,928 |  |
| [Trail C / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-558) | Terrain | 31,706 |  |
| [Trail C / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-559) | Terrain | 19,568 |  |
| [Trail C / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-560) | Terrain | 25,408 |  |
| [Trail C / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-561) | Terrain | 29,408 |  |
| [Trail C / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-562) | Terrain | 28,266 |  |
| [Trail C / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-563) | Terrain | 29,568 |  |
| [Trail C / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-564) | Terrain | 33,168 |  |
| [Trail C / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-565) | Terrain | 19,786 |  |
| [Trail C / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-566) | Terrain | 18,848 |  |
| [Trail C / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-567) | Terrain | 16,560 |  |
| [Trail C / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-568) | Terrain | 27,444 |  |
| [Trail C / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-569) | Terrain | 71,610 |  |
| [Trail D / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-570) | Terrain | 19,256 |  |
| [Trail D / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-571) | Terrain | 47,938 |  |
| [Trail D / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-572) | Terrain | 56,280 |  |
| [Trail D / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-573) | Terrain | 26,468 |  |
| [Trail D / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-574) | Terrain | 85,386 |  |
| [Trail D / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-575) | Terrain | 64,480 |  |
| [Trail D / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-576) | Terrain | 31,808 |  |
| [Trail D / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-577) | Terrain | 81,450 |  |
| [Trail D / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-578) | Terrain | 50,860 |  |
| [Trail D / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-579) | Terrain | 78,972 |  |
| [Trail D / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-580) | Terrain | 94,144 |  |
| [Trail E / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-581) | Terrain | 56,318 |  |
| [Trail E / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-582) | Terrain | 40,324 |  |
| [Trail E / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-583) | Terrain | 57,300 |  |
| [Trail E / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-584) | Terrain | 50,010 |  |
| [Trail E / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-585) | Terrain | 47,444 |  |
| [Trail E / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-586) | Terrain | 66,324 |  |
| [Trail E / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-587) | Terrain | 60,180 |  |
| [Trail E / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-588) | Terrain | 59,840 |  |
| [Trail E / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-589) | Terrain | 45,568 |  |
| [Trail E / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-590) | Terrain | 27,866 |  |
| [Trail E / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-591) | Terrain | 65,520 |  |
| [Trail E / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-592) | Terrain | 63,580 |  |
| [Trail E / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-593) | Terrain | 86,070 |  |
| [Trail E / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-594) | Terrain | 35,612 |  |
| [Trail E / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-595) | Terrain | 6,560 |  |
| [Trail E / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-596) | Terrain | 29,022 |  |
| [Trail E / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-597) | Terrain | 28,622 |  |
| [Trail E / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-598) | Terrain | 49,710 |  |
| [Trail E / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-599) | Terrain | 43,422 |  |
| [Trail E / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-600) | Terrain | 59,502 |  |
| [Trail E / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-601) | Terrain | 45,624 |  |
| [Trail E / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-602) | Terrain | 15,116 |  |
| [Trail F / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-603) | Terrain | 16,628 |  |
| [Trail F / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-604) | Terrain | 17,046 |  |
| [Trail F / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-605) | Terrain | 15,104 |  |
| [Trail F / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-606) | Terrain | 16,544 |  |
| [Trail F / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-607) | Terrain | 16,224 |  |
| [Trail F / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-608) | Terrain | 18,784 |  |
| [Trail F / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-609) | Terrain | 20,304 |  |
| [Trail F / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-610) | Terrain | 15,546 |  |
| [Trail F / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-611) | Terrain | 14,826 |  |
| [Trail F / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-612) | Terrain | 18,040 |  |
| [Trail F / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-613) | Terrain | 17,386 |  |
| [Trail F / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-614) | Terrain | 18,106 |  |
| [Trail F / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-615) | Terrain | 13,668 |  |
| [Trail F / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-616) | Terrain | 14,746 |  |
| [Trail F / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-617) | Terrain | 14,040 |  |
| [Trail F / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-618) | Terrain | 11,494 |  |
| [Trail F / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-619) | Terrain | 19,250 |  |
| [Trail F / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-620) | Terrain | 19,250 |  |
| [Trail F / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-621) | Terrain | 16,558 |  |
| [Trail F / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-622) | Terrain | 17,400 |  |
| [Trail F / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-623) | Terrain | 14,986 |  |
| [Trail F / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-624) | Terrain | 13,466 |  |
| [Trail F / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-625) | Terrain | 16,360 |  |
| [Trail F / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-626) | Terrain | 17,292 |  |
| [Trail F / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-627) | Terrain | 16,012 |  |
| [Trail F / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-628) | Terrain | 16,812 |  |
| [Trail F / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-629) | Terrain | 16,252 |  |
| [Trail F / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-630) | Terrain | 21,524 |  |
| [Trail F / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-631) | Terrain | 21,706 |  |
| [Trail F / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-632) | Terrain | 20,724 |  |
| [Trail F / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-633) | Terrain | 19,278 |  |
| [Trail F / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-634) | Terrain | 19,372 |  |
| [Trail F / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-635) | Terrain | 64,426 |  |
| [Trail F / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-636) | Terrain | 20,614 |  |
| [Trail G / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-637) | Terrain | 16,894 |  |
| [Trail G / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-638) | Terrain | 17,678 |  |
| [Trail G / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-639) | Terrain | 17,998 |  |
| [Trail G / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-640) | Terrain | 20,826 |  |
| [Trail G / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-641) | Terrain | 21,626 |  |
| [Trail G / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-642) | Terrain | 15,786 |  |
| [Trail G / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-643) | Terrain | 18,878 |  |
| [Trail G / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-644) | Terrain | 27,598 |  |
| [Trail G / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-645) | Terrain | 63,924 |  |
| [Trail G / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-646) | Terrain | 18,078 |  |
| [Trail G / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-647) | Terrain | 15,758 |  |
| [Trail G / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-648) | Terrain | 10,666 |  |
| [Trail G / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-649) | Terrain | 22,426 |  |
| [Trail G / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-650) | Terrain | 24,186 |  |
| [Trail G / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-651) | Terrain | 18,266 |  |
| [Trail G / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-652) | Terrain | 16,718 |  |
| [Trail G / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-653) | Terrain | 14,862 |  |
| [Trail G / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-654) | Terrain | 35,284 |  |
| [Trail G / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-655) | Terrain | 23,422 |  |
| [Trail G / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-656) | Terrain | 32,510 |  |
| [Trail G / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-657) | Terrain | 35,950 |  |
| [Trail G / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-658) | Terrain | 20,644 |  |
| [Trail G / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-659) | Terrain | 18,826 |  |
| [Trail G / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-660) | Terrain | 17,924 |  |
| [Trail G / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-661) | Terrain | 14,302 |  |

</details>

<details>
<summary>Natural caves (284)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Cave section A / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-072) | Terrain | 93 |  |
| [Cave section A / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-073) | Terrain | 161 |  |
| [Cave section A / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-084) | Terrain | 1,185 |  |
| [Cave section A / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-095) | Terrain | 1,734 |  |
| [Cave section A / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-106) | Terrain | 346 |  |
| [Cave section A / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-115) | Terrain | 9,018 |  |
| [Cave section A / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-116) | Terrain | 1,069 |  |
| [Cave section A / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-117) | Terrain | 383 |  |
| [Cave section A / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-118) | Terrain | 14,701 |  |
| [Cave section A / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-119) | Terrain | 14,149 |  |
| [Cave section A / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-074) | Terrain | 5,175 |  |
| [Cave section A / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-075) | Terrain | 11,256 |  |
| [Cave section A / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-076) | Terrain | 10,597 |  |
| [Cave section A / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-077) | Terrain | 5,161 |  |
| [Cave section A / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-078) | Terrain | 19,177 |  |
| [Cave section A / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-079) | Terrain | 39 |  |
| [Cave section A / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-080) | Terrain | 27,408 |  |
| [Cave section A / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-081) | Terrain | 26,075 |  |
| [Cave section A / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-082) | Terrain | 464 |  |
| [Cave section A / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-083) | Terrain | 620 |  |
| [Cave section A / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-085) | Terrain | 24,379 |  |
| [Cave section A / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-086) | Terrain | 15,950 |  |
| [Cave section A / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-087) | Terrain | 1,025 |  |
| [Cave section A / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-088) | Terrain | 3,467 |  |
| [Cave section A / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-089) | Terrain | 10,024 |  |
| [Cave section A / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-090) | Terrain | 4,947 |  |
| [Cave section A / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-091) | Terrain | 136 |  |
| [Cave section A / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-092) | Terrain | 1,492 |  |
| [Cave section A / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-093) | Terrain | 1,536 |  |
| [Cave section A / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-094) | Terrain | 7,301 |  |
| [Cave section A / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-096) | Terrain | 8,642 |  |
| [Cave section A / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-097) | Terrain | 1,154 |  |
| [Cave section A / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-098) | Terrain | 15,703 |  |
| [Cave section A / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-099) | Terrain | 656 |  |
| [Cave section A / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-100) | Terrain | 205 |  |
| [Cave section A / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-101) | Terrain | 17,104 |  |
| [Cave section A / 37](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-102) | Terrain | 13,830 |  |
| [Cave section A / 38](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-103) | Terrain | 1,702 |  |
| [Cave section A / 39](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-104) | Terrain | 12,295 |  |
| [Cave section A / 40](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-105) | Terrain | 11,043 |  |
| [Cave section A / 41](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-107) | Terrain | 415 |  |
| [Cave section A / 42](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-108) | Terrain | 2,791 |  |
| [Cave section A / 43](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-109) | Terrain | 10,875 |  |
| [Cave section A / 44](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-110) | Terrain | 8,937 |  |
| [Cave section A / 45](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-111) | Terrain | 9,631 |  |
| [Cave section A / 46](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-112) | Terrain | 4,876 |  |
| [Cave section A / 47](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-113) | Terrain | 655 |  |
| [Cave section A / 48](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-114) | Terrain | 414 |  |
| [Cave section B / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-121) | Terrain | 2 |  |
| [Cave section B / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-122) | Terrain | 4 |  |
| [Cave section B / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-133) | Terrain | 2,498 |  |
| [Cave section B / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-144) | Terrain | 4,959 |  |
| [Cave section B / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-155) | Terrain | 219 |  |
| [Cave section B / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-164) | Terrain | 1,727 |  |
| [Cave section B / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-165) | Terrain | 27,052 |  |
| [Cave section B / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-166) | Terrain | 6,577 |  |
| [Cave section B / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-167) | Terrain | 7,663 |  |
| [Cave section B / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-168) | Terrain | 3,526 |  |
| [Cave section B / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-123) | Terrain | 5,295 |  |
| [Cave section B / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-124) | Terrain | 20,547 |  |
| [Cave section B / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-125) | Terrain | 17,604 |  |
| [Cave section B / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-126) | Terrain | 14,370 |  |
| [Cave section B / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-127) | Terrain | 4,429 |  |
| [Cave section B / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-128) | Terrain | 10,104 |  |
| [Cave section B / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-129) | Terrain | 27,662 |  |
| [Cave section B / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-130) | Terrain | 22,576 |  |
| [Cave section B / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-131) | Terrain | 2,326 |  |
| [Cave section B / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-132) | Terrain | 16,104 |  |
| [Cave section B / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-134) | Terrain | 1,781 |  |
| [Cave section B / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-135) | Terrain | 2,883 |  |
| [Cave section B / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-136) | Terrain | 125 |  |
| [Cave section B / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-137) | Terrain | 42,368 |  |
| [Cave section B / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-138) | Terrain | 36,855 |  |
| [Cave section B / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-139) | Terrain | 12,768 |  |
| [Cave section B / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-140) | Terrain | 735 |  |
| [Cave section B / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-141) | Terrain | 13,376 |  |
| [Cave section B / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-142) | Terrain | 2,716 |  |
| [Cave section B / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-143) | Terrain | 11,333 |  |
| [Cave section B / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-145) | Terrain | 159 |  |
| [Cave section B / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-146) | Terrain | 188 |  |
| [Cave section B / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-147) | Terrain | 2,238 |  |
| [Cave section B / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-148) | Terrain | 9,393 |  |
| [Cave section B / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-149) | Terrain | 11,087 |  |
| [Cave section B / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-150) | Terrain | 230 |  |
| [Cave section B / 37](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-151) | Terrain | 2,099 |  |
| [Cave section B / 38](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-152) | Terrain | 5,493 |  |
| [Cave section B / 39](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-153) | Terrain | 2,500 |  |
| [Cave section B / 40](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-154) | Terrain | 114 |  |
| [Cave section B / 41](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-156) | Terrain | 14,376 |  |
| [Cave section B / 42](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-157) | Terrain | 1,705 |  |
| [Cave section B / 43](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-158) | Terrain | 1,691 |  |
| [Cave section B / 44](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-159) | Terrain | 8,946 |  |
| [Cave section B / 45](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-160) | Terrain | 1,815 |  |
| [Cave section B / 46](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-161) | Terrain | 1,193 |  |
| [Cave section B / 47](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-162) | Terrain | 106 |  |
| [Cave section B / 48](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-163) | Terrain | 1,679 |  |
| [Cave section C / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-170) | Terrain | 23 |  |
| [Cave section C / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-171) | Terrain | 16 |  |
| [Cave section C / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-182) | Terrain | 169 |  |
| [Cave section C / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-188) | Terrain | 184 |  |
| [Cave section C / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-189) | Terrain | 198 |  |
| [Cave section C / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-190) | Terrain | 199 |  |
| [Cave section C / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-191) | Terrain | 6,923 |  |
| [Cave section C / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-192) | Terrain | 2,421 |  |
| [Cave section C / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-193) | Terrain | 14,482 |  |
| [Cave section C / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-194) | Terrain | 2,081 |  |
| [Cave section C / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-172) | Terrain | 33,555 |  |
| [Cave section C / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-173) | Terrain | 933 |  |
| [Cave section C / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-174) | Terrain | 171 |  |
| [Cave section C / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-175) | Terrain | 8,574 |  |
| [Cave section C / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-176) | Terrain | 19,849 |  |
| [Cave section C / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-177) | Terrain | 18,448 |  |
| [Cave section C / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-178) | Terrain | 2,216 |  |
| [Cave section C / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-179) | Terrain | 9,164 |  |
| [Cave section C / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-180) | Terrain | 18,329 |  |
| [Cave section C / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-181) | Terrain | 427 |  |
| [Cave section C / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-183) | Terrain | 41,619 |  |
| [Cave section C / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-184) | Terrain | 2,813 |  |
| [Cave section C / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-185) | Terrain | 13,801 |  |
| [Cave section C / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-186) | Terrain | 8,162 |  |
| [Cave section C / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-187) | Terrain | 91 |  |
| [Cave section D / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-196) | Terrain | 9 |  |
| [Cave section D / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-197) | Terrain | 7 |  |
| [Cave section D / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-208) | Terrain | 1,675 |  |
| [Cave section D / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-219) | Terrain | 267 |  |
| [Cave section D / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-226) | Terrain | 7,692 |  |
| [Cave section D / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-227) | Terrain | 2,614 |  |
| [Cave section D / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-228) | Terrain | 10,877 |  |
| [Cave section D / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-229) | Terrain | 251 |  |
| [Cave section D / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-230) | Terrain | 2,930 |  |
| [Cave section D / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-231) | Terrain | 5,599 |  |
| [Cave section D / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-198) | Terrain | 60 |  |
| [Cave section D / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-199) | Terrain | 39,802 |  |
| [Cave section D / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-200) | Terrain | 1,279 |  |
| [Cave section D / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-201) | Terrain | 6,002 |  |
| [Cave section D / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-202) | Terrain | 6,074 |  |
| [Cave section D / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-203) | Terrain | 17,498 |  |
| [Cave section D / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-204) | Terrain | 7,740 |  |
| [Cave section D / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-205) | Terrain | 13,722 |  |
| [Cave section D / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-206) | Terrain | 20,556 |  |
| [Cave section D / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-207) | Terrain | 10,055 |  |
| [Cave section D / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-209) | Terrain | 38,453 |  |
| [Cave section D / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-210) | Terrain | 6,336 |  |
| [Cave section D / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-211) | Terrain | 181 |  |
| [Cave section D / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-212) | Terrain | 200 |  |
| [Cave section D / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-213) | Terrain | 5,064 |  |
| [Cave section D / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-214) | Terrain | 2,327 |  |
| [Cave section D / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-215) | Terrain | 3,237 |  |
| [Cave section D / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-216) | Terrain | 242 |  |
| [Cave section D / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-217) | Terrain | 270 |  |
| [Cave section D / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-218) | Terrain | 4,397 |  |
| [Cave section D / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-220) | Terrain | 6,767 |  |
| [Cave section D / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-221) | Terrain | 395 |  |
| [Cave section D / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-222) | Terrain | 13,371 |  |
| [Cave section D / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-223) | Terrain | 118 |  |
| [Cave section D / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-224) | Terrain | 666 |  |
| [Cave section D / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-225) | Terrain | 6,067 |  |
| [Cave section E / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-234) | Terrain | 125 |  |
| [Cave section E / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-235) | Terrain | 197 |  |
| [Cave section E / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-246) | Terrain | 767 |  |
| [Cave section E / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-250) | Terrain | 826 |  |
| [Cave section E / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-251) | Terrain | 1,729 |  |
| [Cave section E / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-252) | Terrain | 1,539 |  |
| [Cave section E / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-253) | Terrain | 9,168 |  |
| [Cave section E / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-254) | Terrain | 8,372 |  |
| [Cave section E / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-255) | Terrain | 1,795 |  |
| [Cave section E / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-256) | Terrain | 25,479 |  |
| [Cave section E / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-236) | Terrain | 1,464 |  |
| [Cave section E / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-237) | Terrain | 6,962 |  |
| [Cave section E / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-238) | Terrain | 32,493 |  |
| [Cave section E / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-239) | Terrain | 39,598 |  |
| [Cave section E / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-240) | Terrain | 1,088 |  |
| [Cave section E / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-241) | Terrain | 26,979 |  |
| [Cave section E / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-242) | Terrain | 35,104 |  |
| [Cave section E / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-243) | Terrain | 488 |  |
| [Cave section E / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-244) | Terrain | 22,247 |  |
| [Cave section E / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-245) | Terrain | 15,932 |  |
| [Cave section E / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-247) | Terrain | 3,679 |  |
| [Cave section E / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-248) | Terrain | 10,407 |  |
| [Cave section E / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-249) | Terrain | 2,606 |  |
| [Cave section F / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-258) | Terrain | 8 |  |
| [Cave section F / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-259) | Terrain | 9 |  |
| [Cave section F / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-270) | Terrain | 401 |  |
| [Cave section F / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-281) | Terrain | 1,568 |  |
| [Cave section F / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-292) | Terrain | 3,865 |  |
| [Cave section F / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-298) | Terrain | 230 |  |
| [Cave section F / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-299) | Terrain | 6,806 |  |
| [Cave section F / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-300) | Terrain | 9,515 |  |
| [Cave section F / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-301) | Terrain | 19,791 |  |
| [Cave section F / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-302) | Terrain | 20,207 |  |
| [Cave section F / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-260) | Terrain | 21,580 |  |
| [Cave section F / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-261) | Terrain | 21,121 |  |
| [Cave section F / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-262) | Terrain | 19,319 |  |
| [Cave section F / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-263) | Terrain | 20,928 |  |
| [Cave section F / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-264) | Terrain | 4,974 |  |
| [Cave section F / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-265) | Terrain | 2,762 |  |
| [Cave section F / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-266) | Terrain | 1,449 |  |
| [Cave section F / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-267) | Terrain | 147 |  |
| [Cave section F / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-268) | Terrain | 6,467 |  |
| [Cave section F / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-269) | Terrain | 6,012 |  |
| [Cave section F / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-271) | Terrain | 1,427 |  |
| [Cave section F / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-272) | Terrain | 13,393 |  |
| [Cave section F / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-273) | Terrain | 16,882 |  |
| [Cave section F / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-274) | Terrain | 1,474 |  |
| [Cave section F / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-275) | Terrain | 23,426 |  |
| [Cave section F / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-276) | Terrain | 5,288 |  |
| [Cave section F / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-277) | Terrain | 14,019 |  |
| [Cave section F / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-278) | Terrain | 104 |  |
| [Cave section F / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-279) | Terrain | 100 |  |
| [Cave section F / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-280) | Terrain | 115 |  |
| [Cave section F / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-282) | Terrain | 1,565 |  |
| [Cave section F / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-283) | Terrain | 1,784 |  |
| [Cave section F / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-284) | Terrain | 10,403 |  |
| [Cave section F / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-285) | Terrain | 10,646 |  |
| [Cave section F / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-286) | Terrain | 18,613 |  |
| [Cave section F / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-287) | Terrain | 18,150 |  |
| [Cave section F / 37](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-288) | Terrain | 15,603 |  |
| [Cave section F / 38](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-289) | Terrain | 15,618 |  |
| [Cave section F / 39](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-290) | Terrain | 3,988 |  |
| [Cave section F / 40](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-291) | Terrain | 2,030 |  |
| [Cave section F / 41](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-293) | Terrain | 1,028 |  |
| [Cave section F / 42](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-294) | Terrain | 1,021 |  |
| [Cave section F / 43](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-295) | Terrain | 5,715 |  |
| [Cave section F / 44](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-296) | Terrain | 13 |  |
| [Cave section F / 45](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-297) | Terrain | 3,836 |  |
| [Cave section G / 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-303) | Terrain | 62 |  |
| [Cave section G / 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-304) | Terrain | 90 |  |
| [Cave section G / 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-315) | Terrain | 1,386 |  |
| [Cave section G / 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-326) | Terrain | 1,486 |  |
| [Cave section G / 05](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-337) | Terrain | 835 |  |
| [Cave section G / 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-348) | Terrain | 10,551 |  |
| [Cave section G / 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-350) | Terrain | 1,717 |  |
| [Cave section G / 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-351) | Terrain | 3,018 |  |
| [Cave section G / 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-352) | Terrain | 2,234 |  |
| [Cave section G / 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-353) | Terrain | 17,818 |  |
| [Cave section G / 11](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-305) | Terrain | 14,371 |  |
| [Cave section G / 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-306) | Terrain | 3,422 |  |
| [Cave section G / 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-307) | Terrain | 327 |  |
| [Cave section G / 14](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-308) | Terrain | 15,566 |  |
| [Cave section G / 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-309) | Terrain | 14,975 |  |
| [Cave section G / 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-310) | Terrain | 14,032 |  |
| [Cave section G / 17](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-311) | Terrain | 2,379 |  |
| [Cave section G / 18](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-312) | Terrain | 12,115 |  |
| [Cave section G / 19](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-313) | Terrain | 14,116 |  |
| [Cave section G / 20](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-314) | Terrain | 2,602 |  |
| [Cave section G / 21](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-316) | Terrain | 19,945 |  |
| [Cave section G / 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-317) | Terrain | 16,813 |  |
| [Cave section G / 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-318) | Terrain | 11,716 |  |
| [Cave section G / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-319) | Terrain | 9,323 |  |
| [Cave section G / 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-320) | Terrain | 5,510 |  |
| [Cave section G / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-321) | Terrain | 1,204 |  |
| [Cave section G / 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-322) | Terrain | 1,872 |  |
| [Cave section G / 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-323) | Terrain | 2,036 |  |
| [Cave section G / 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-324) | Terrain | 7,872 |  |
| [Cave section G / 30](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-325) | Terrain | 8,583 |  |
| [Cave section G / 31](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-327) | Terrain | 2,457 |  |
| [Cave section G / 32](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-328) | Terrain | 14,502 |  |
| [Cave section G / 33](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-329) | Terrain | 1,923 |  |
| [Cave section G / 34](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-330) | Terrain | 45 |  |
| [Cave section G / 35](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-331) | Terrain | 2,088 |  |
| [Cave section G / 36](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-332) | Terrain | 24,886 |  |
| [Cave section G / 37](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-333) | Terrain | 15,550 |  |
| [Cave section G / 38](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-334) | Terrain | 50 |  |
| [Cave section G / 39](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-335) | Terrain | 19,792 |  |
| [Cave section G / 40](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-336) | Terrain | 17,710 |  |
| [Cave section G / 41](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-338) | Terrain | 9,693 |  |
| [Cave section G / 42](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-339) | Terrain | 2,058 |  |
| [Cave section G / 43](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-340) | Terrain | 10,760 |  |
| [Cave section G / 44](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-341) | Terrain | 10,605 |  |
| [Cave section G / 45](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-342) | Terrain | 650 |  |
| [Cave section G / 46](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-343) | Terrain | 28,458 |  |
| [Cave section G / 47](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-344) | Terrain | 19,993 |  |
| [Cave section G / 48](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-345) | Terrain | 10,955 |  |
| [Cave section G / 49](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-346) | Terrain | 10,615 |  |
| [Cave section G / 50](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-347) | Terrain | 13,958 |  |
| [Cave section G / 51](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-349) | Terrain | 12,708 |  |
| [Pool A / 49](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-120) | Terrain | 24 |  |
| [Pool B / 49](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-169) | Terrain | 24 |  |
| [Pool C / 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-195) | Terrain | 24 |  |
| [Pool D / 37](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-232) | Terrain | 24 |  |
| [Pool D / 38](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-233) | Terrain | 24 |  |
| [Pool E / 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-257) | Terrain | 24 |  |
| [Pool G / 52](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-354) | Terrain | 24 |  |
| [Pool G / 53](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-355) | Terrain | 24 |  |

</details>

<details>
<summary>Ruined city (18)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Aqueduct A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-336) | Buildings | 10,633 |  |
| [Aqueduct B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-337) | Buildings | 3,988 |  |
| [Arcade A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-338) | Buildings | 39,080 |  |
| [Arcade B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-339) | Buildings | 39,935 |  |
| [Bell](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-340) | Props | 17,759 |  |
| [Cairn](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-341) | Buildings | 3,080 |  |
| [Crown](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-342) | Buildings | 79,230 |  |
| [Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-343) | Buildings | 30,226 |  |
| [Gatehouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-344) | Buildings | 30,046 |  |
| [Hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-345) | Buildings | 195,002 |  |
| [Monument](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-346) | Buildings | 1,750 |  |
| [Stump](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-347) | Buildings | 8,769 |  |
| [Tower A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-348) | Buildings | 21,660 |  |
| [Tower B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-349) | Buildings | 9,639 |  |
| [Wall A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-350) | Buildings | 6,958 |  |
| [Wall B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-351) | Buildings | 5,618 |  |
| [Wing A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-352) | Buildings | 38,493 |  |
| [Wing B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-353) | Buildings | 26,217 |  |

</details>

<details>
<summary>Stone hut (1)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Hut](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-357) | Buildings | 8,002 |  |

</details>

<details>
<summary>Throne hall (11)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Banner](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-246) | Props | 1,104 | Edge overlay |
| [Bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-247) | Buildings | 10,490 | Edge overlay |
| [Bowl](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-248) | Props | 678 | Edge overlay |
| [Cave](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-249) | Buildings | 11,676 |  |
| [Choir](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-250) | Buildings | 3,110 | Edge overlay |
| [End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-252) | Buildings | 10,494 | Edge overlay |
| [Front](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-253) | Buildings | 28,177 | Edge overlay |
| [Lamp](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-254) | Props | 3,036 | Edge overlay |
| [Plinth](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-255) | Props | 11,484 | Edge overlay |
| [Royal dais](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-251) | Buildings | 114,593 | Edge overlay |
| [Shell](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-256) | Buildings | 2,396 | Edge overlay |

</details>

<details>
<summary>Timber cottages (16)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Butcher](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-018) | Buildings | 65,858 |  |
| [House 01](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-019) | Buildings | 43,828 |  |
| [House 02](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-020) | Buildings | 66,200 |  |
| [House 03](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-021) | Buildings | 54,508 |  |
| [House 04](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-022) | Buildings | 49,778 |  |
| [House 06](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-023) | Buildings | 58,204 |  |
| [House 07](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-024) | Buildings | 57,372 |  |
| [House 08](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-025) | Buildings | 44,824 |  |
| [House 09](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-026) | Buildings | 54,826 |  |
| [House 10](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-027) | Buildings | 53,906 |  |
| [House 12](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-028) | Buildings | 48,786 |  |
| [House 13](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-029) | Buildings | 43,548 |  |
| [House 15](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-030) | Buildings | 58,934 |  |
| [House 16](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-031) | Buildings | 34,416 |  |
| [Inn](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-032) | Buildings | 98,092 |  |
| [Smithy](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-033) | Buildings | 68,908 |  |

</details>

<details>
<summary>Tree towers (7)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Iris tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-182) | Buildings | 60,864 | 4 LODs |
| [Lily tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-183) | Buildings | 86,288 | 4 LODs |
| [Linden tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-184) | Buildings | 216,954 | 4 LODs |
| [Queen tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-185) | Buildings | 242,324 | 4 LODs |
| [Reed tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-186) | Buildings | 70,092 | 4 LODs |
| [Sky Way](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-187) | Buildings | 16,834 | 4 LODs |
| [Umbel tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-188) | Buildings | 80,610 | 4 LODs |

</details>

<details>
<summary>Underground passages (73)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Altar](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-064) | Underground | 266 |  |
| [Basin](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-065) | Underground | 682 |  |
| [Bell](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-066) | Underground | 792 |  |
| [Cell](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-069) | Underground | 4,238 |  |
| [Cell 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-234) | Underground | 4,112 |  |
| [Cell End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-070) | Underground | 4,482 |  |
| [Chandelier](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-071) | Underground | 1,992 |  |
| [Chasm](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-072) | Underground | 29,247 |  |
| [Cistern Bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-073) | Underground | 5,138 |  |
| [Collar](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-074) | Underground | 3,464 |  |
| [Collar Up](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-075) | Underground | 3,464 |  |
| [Crawl](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-076) | Underground | 1,636 |  |
| [Crawl 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-236) | Underground | 2,102 |  |
| [Crawl Turn](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-078) | Underground | 2,004 |  |
| [Crest 22](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-079) | Underground | 170 |  |
| [Crest 23](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-080) | Underground | 214 |  |
| [Crest 24](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-081) | Underground | 258 |  |
| [Crest 25](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-082) | Underground | 302 |  |
| [Crest 26](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-083) | Underground | 346 |  |
| [Crest 27](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-084) | Underground | 390 |  |
| [Crest 28](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-085) | Underground | 434 |  |
| [Crest 29](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-086) | Underground | 478 |  |
| [Crystal A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-087) | Underground | 454 |  |
| [Crystal B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-088) | Underground | 382 |  |
| [Crystal C](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-089) | Underground | 252 |  |
| [Crystal Cave](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-090) | Underground | 14,868 |  |
| [Day Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-091) | Underground | 3,828 |  |
| [Deep End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-092) | Underground | 2 |  |
| [Deep Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-093) | Underground | 11,460 |  |
| [Delve](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-094) | Underground | 10,760 |  |
| [Delve 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-095) | Underground | 8,998 |  |
| [Delve Up](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-096) | Underground | 10,886 |  |
| [Dome](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-097) | Underground | 1,904 |  |
| [Door](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-230) | Props | 1,148 |  |
| [End Falls](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-237) | Underground | 1,814 |  |
| [End Hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-238) | Underground | 1,940 |  |
| [Fractured cave](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-068) | Underground | 14,971 |  |
| [Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-098) | Underground | 5,836 |  |
| [Great Bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-099) | Underground | 11,116 |  |
| [Great screen](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-103) | Underground | 9,664 |  |
| [Greatb End](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-101) | Underground | 11,116 |  |
| [Greatbay 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-100) | Underground | 11,002 |  |
| [Greatbend 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-102) | Underground | 11,002 |  |
| [Guard Wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-104) | Underground | 1,708 |  |
| [Hall Floor](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-105) | Underground | 1,038 |  |
| [Hall Wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-106) | Underground | 3,550 |  |
| [Hallwall 2](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-107) | Underground | 3,454 |  |
| [Heap](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-109) | Underground | 5,594 |  |
| [Hearth](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-110) | Underground | 1,497 |  |
| [Hidden cell](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-233) | Underground | 4,196 |  |
| [Hidden crawl](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-235) | Underground | 1,650 |  |
| [Mine Cave](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-111) | Underground | 14,736 |  |
| [Mine headframe](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-108) | Underground | 1,398 |  |
| [Monolith](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-112) | Underground | 234 |  |
| [Post](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-113) | Underground | 670 |  |
| [Props](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-114) | Underground | 836 |  |
| [Rails](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-115) | Underground | 464 |  |
| [Relic](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-116) | Underground | 166 |  |
| [Room Wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-118) | Underground | 1,622 |  |
| [Roomlit](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-117) | Underground | 1,960 |  |
| [Rubble](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-119) | Underground | 572 |  |
| [Screen](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-120) | Underground | 4,782 |  |
| [Side Door](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-231) | Props | 756 |  |
| [Slit](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-239) | Underground | 2,006 |  |
| [Stone](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-232) | Props | 40 |  |
| [Stone boss](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-067) | Underground | 600 |  |
| [Tunnel lamp](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-077) | Underground | 2,060 |  |
| [Watch](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-240) | Underground | 334 |  |
| [Way](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-121) | Underground | 6,400 |  |
| [Way Dim](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-122) | Underground | 5,594 |  |
| [Way Door](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-123) | Underground | 7,484 |  |
| [Way Niche](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-124) | Underground | 7,200 |  |
| [Way Up](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-125) | Underground | 6,302 |  |

</details>

<details>
<summary>Village figures (13)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Armoured scout A](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-001) | Characters | 19,920 | 3 LODs |
| [Armoured scout B](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-002) | Characters | 28,462 | 3 LODs |
| [Armoured scout C](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-003) | Characters | 22,925 | 3 LODs |
| [Butcher](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-007) | Characters | 44,660 | 3 LODs |
| [Elder](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-008) | Characters | 50,602 | 3 LODs |
| [Farmer](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-009) | Characters | 52,086 | 3 LODs |
| [Grandmother](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-010) | Characters | 40,634 | 3 LODs |
| [Innkeeper](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-011) | Characters | 53,143 | 3 LODs |
| [Maid](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-012) | Characters | 43,729 | 3 LODs |
| [Mounted guard](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-006) | Characters | 168,483 |  |
| [Smith](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-013) | Characters | 47,797 | 3 LODs |
| [Weaver](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-014) | Characters | 44,991 | 3 LODs |
| [Woodcutter](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-015) | Characters | 59,749 | 3 LODs |

</details>

<details>
<summary>Village frames (18)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Barn frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-039) | Buildings | 17,528 | Edge overlay |
| [Cart shed](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-040) | Props | 3,724 | Edge overlay |
| [Carved mill sign](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-052) | Props | 3,280 | Edge overlay |
| [Hanging lamp post](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-047) | Props | 240 | Edge overlay |
| [Haystack](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-045) | Props | 286 | Edge overlay |
| [Inn frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-046) | Buildings | 24,254 | Edge overlay |
| [Mill footing](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-049) | Props | 14,092 | Edge overlay |
| [Mill frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-048) | Buildings | 17,200 | Edge overlay |
| [Mill sails](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-050) | Props | 6,476 | Edge overlay |
| [Open cottage frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-044) | Buildings | 16,562 | Edge overlay |
| [Scarecrow support](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-054) | Props | 44 | Edge overlay |
| [Shingled cottage frame A](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-042) | Buildings | 12,098 | Edge overlay |
| [Shingled cottage frame B](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-043) | Buildings | 13,478 | Edge overlay |
| [Smithy frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-051) | Buildings | 11,100 | Edge overlay |
| [Stacked firewood](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-056) | Props | 6,576 | Edge overlay |
| [Thatched cottage frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-041) | Buildings | 12,262 | Edge overlay |
| [Washing line](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-055) | Props | 1,528 | Edge overlay |
| [Well canopy](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-053) | Props | 4,286 | Edge overlay |

</details>

<details>
<summary>Volcanic peaks (20)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Blade](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-480) | Terrain | 182,783 | 4 LODs |
| [Brazier](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-481) | Props | 594 |  |
| [Claw](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-484) | Terrain | 250,176 | 4 LODs |
| [Crown](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-485) | Terrain | 392,442 | 4 LODs |
| [Dike A](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-486) | Terrain | 38,556 |  |
| [Dike B](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-487) | Terrain | 27,468 |  |
| [Dike C](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-488) | Terrain | 17,892 |  |
| [Fang](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-489) | Terrain | 213,278 | 4 LODs |
| [Fell](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-490) | Terrain | 215,851 |  |
| [Gibbet](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-491) | Terrain | 546 |  |
| [Jaw](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-494) | Terrain | 2,460 |  |
| [Pinnacle A](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-492) | Terrain | 570,427 |  |
| [Pinnacle B](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-493) | Terrain | 306,083 |  |
| [Pinnacle C](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-495) | Terrain | 162,179 |  |
| [Raven](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-496) | Terrain | 148 |  |
| [Scorched rock A](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-482) | Terrain | 1,436 |  |
| [Scorched rock B](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-483) | Terrain | 1,436 |  |
| [Shard](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-497) | Terrain | 22,130 | 4 LODs |
| [Teeth](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-498) | Terrain | 87,825 | 4 LODs |
| [Twin](https://fedefirefox.github.io/wingmates/catalogue/?asset=terrain-499) | Terrain | 295,064 | 4 LODs |

</details>

<details>
<summary>Wharf (16)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Boat](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-329) | Boats | 4,830 |  |
| [Boat Cargo](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-330) | Boats | 13,744 |  |
| [Dock Crane](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-331) | Buildings | 1,774 |  |
| [Fish Rack](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-332) | Props | 8,238 |  |
| [Fork Tower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-288) | Buildings | 96,292 |  |
| [Jetty Bay](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-333) | Buildings | 3,096 |  |
| [Jetty Head](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-334) | Buildings | 5,040 |  |
| [Jetty Ramp](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-335) | Buildings | 2,248 |  |
| [Ship Stocks](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-289) | Buildings | 23,256 |  |
| [Ship Timber](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-290) | Buildings | 3,296 |  |
| [Shore A](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-354) | Buildings | 2,080 |  |
| [Shore B](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-355) | Buildings | 1,040 |  |
| [Shore C](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-356) | Buildings | 2,640 |  |
| [Sluice](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-291) | Buildings | 26,990 |  |
| [Storm Bell](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-292) | Props | 8,756 |  |
| [Town Scale](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-293) | Buildings | 21,696 |  |

</details>

<details>
<summary>Woodland village (23)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Bloom](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-207) | Buildings | 79,156 |  |
| [Bower](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-208) | Buildings | 38,302 |  |
| [Bridge](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-209) | Buildings | 6,948 |  |
| [Cloister](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-210) | Buildings | 42,508 |  |
| [Court](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-211) | Buildings | 2,544 |  |
| [Garden](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-212) | Buildings | 6,246 |  |
| [Gate](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-213) | Buildings | 74,980 |  |
| [Hall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-214) | Buildings | 258,944 |  |
| [House](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-215) | Buildings | 39,115 |  |
| [Lamp](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-216) | Props | 2,187 |  |
| [Longhouse](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-217) | Buildings | 51,639 |  |
| [Palace](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-218) | Buildings | 91,614 |  |
| [Path](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-219) | Buildings | 1,416 |  |
| [Platform](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-220) | Buildings | 12,302 |  |
| [Rail](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-221) | Buildings | 450 |  |
| [Roost](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-222) | Buildings | 29,520 |  |
| [Span](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-223) | Buildings | 10,422 |  |
| [Spiral stair tree](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-226) | Buildings | 16,348 |  |
| [Spire](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-224) | Buildings | 109,644 |  |
| [Spring](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-225) | Buildings | 5,524 |  |
| [Sway](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-227) | Buildings | 11,340 |  |
| [Tree room](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-228) | Buildings | 38,071 |  |
| [Wall](https://fedefirefox.github.io/wingmates/catalogue/?asset=build-229) | Buildings | 4,948 |  |

</details>

<details>
<summary>Workshop tools (10)</summary>

| Model | Category | Triangles | Extras |
| --- | --- | ---: | --- |
| [Axe](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-016) | Props | 214 |  |
| [Basket](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-017) | Props | 1,878 |  |
| [Bench](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-018) | Props | 256 |  |
| [Bucket](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-020) | Props | 500 |  |
| [Chopping block](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-019) | Props | 510 |  |
| [Hammer](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-021) | Props | 224 |  |
| [Rail](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-022) | Props | 432 |  |
| [Scout Shield](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-004) | Props | 1,844 |  |
| [Scout Sword](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-005) | Props | 686 |  |
| [Sickle](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-023) | Props | 200 |  |

</details>
