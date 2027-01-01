# WingMates asset index

[Browse the illustrated catalogue](https://fedefirefox.github.io/wingmates/catalogue/) · [Download on Hugging Face](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets) · [Generators and shader](generators) · [Skills](plugins/wingmates/skills) · [Play and support Wings of Alagaësia](https://fedefirefox96.itch.io/wings-of-alagaesia)

**[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)** covers WingMates contributions to the collection and the generators. Credit WingMates, link the source and license, and state your changes. Commercial use requires separate permission. [Read the scope and exclusions](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/LICENSE.md).

Choose a title to see its preview, dimensions, materials, download links and SHA-256 digest. Use the collection headings to browse all 440 models and 12 texture sets here on GitHub.

- **Flight and resting dragons**. [Blue Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=blue-dragon) carries a saddle. [Black Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=black-dragon) and [Golden Dragon](https://fedefirefox.github.io/wingmates/catalogue/?asset=golden-dragon) have different ringed spines and separate coiled poses with breathing and blinking. All three flight rigs feature 14 clips across three LODs, with embedded maps up to 4K. [Extract maps](generators/dragon_maps.py), [adjust the shader](generators/dragon-surface.hlsl) or [generate motion](generators/dragon_rest.py). [Download and import guide](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/dragon/README.md).
- **Ember study**. [Ember](https://fedefirefox.github.io/wingmates/catalogue/?asset=ember) includes 109 joints, 14 clips and three alternative mesh resolutions. Choose one LOD per viewing distance. Its [scale shader](generators/ember-grain.hlsl), [wing mask](https://fedefirefox.github.io/wingmates/catalogue/?asset=map-wing) and [procedural wingbeat](generators/wingbeat.py) are separate resources. The base mesh and clips use CC0 sources by Daniel Gruginski and Grab3D. [Setup and credits](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/dragon/README.md).
- **Scenery**. Import GLBs in metres with Y up. The 429 architectural and maritime meshes have UVs and vertex colours. Assign tiled surfaces to the material slots for closer shots. Port includes individual paving, road and stair sections.
- **Campsite**. Seven props include 1K texture maps. For close shots, match each material name to its full atlas. The atlases incorporate [Poly Haven CC0 inputs](https://polyhaven.com/license).
- **Textures**. [Read the channel guide](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/textures/README.md) before importing. Use linear sampling for normal, mask and packed data. [Generate new maps](generators/README.md).

The original CC0 inputs remain CC0. This collection excludes the game executable, engine, story characters and private game project.

## Contents

<details>
<summary>Textures (12)</summary>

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
