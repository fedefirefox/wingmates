# WingMates generators and shader source

[Search the catalogue](https://fedefirefox.github.io/wingmates/catalogue/) · [Asset index](../CATALOGUE.md) · [Download the collection](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets) · [Play and support the game](https://fedefirefox96.itch.io/wings-of-alagaesia)

The original files in this directory are licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit WingMates, link the source and license, and indicate changes. Commercial use requires separate permission. The repository's MIT license excludes this directory. External libraries keep their own licenses.

## Blue, Black and Golden Dragons

[Download the rigs and resting poses](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/tree/main/dragon) · [Setup, credits and LOD table](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/dragon/README.md)

Use Python 3 from the repository root. Both scripts use the standard library.

```sh
python generators/dragon_maps.py blue-lod0.glb blue-textures
python generators/dragon_rest.py black --seconds 40
python generators/dragon_rest.py golden --seconds 40
```

[dragon_maps.py](dragon_maps.py) writes six JPEGs and credit information into a new directory. It accepts every flight LOD and both resting GLBs in this trio. Base colours use sRGB. Import normals as linear data. The full detail rig uses 4K maps, midrange and coiled variants use 2K, and distant versions use 1K.

[dragon_rest.py](dragon_rest.py) prints time, Inhale, Blink and LidArc at 30 samples per second. Import black-rest.glb or golden-rest.glb and use the three weights on the corresponding morph targets. Disable the built-in Rest and Blink clips when driving these values. Use weights(seconds, dragon, phase) each frame for continuous timing. The single Rest clip has a blink in each loop. The generator gives the eyelids a separate clock.

[dragon-surface.hlsl](dragon-surface.hlsl) provides the following optional material and motion functions.

| Function | Inputs and result |
| --- | --- |
| WMDragonSurface | Feed the linear value sampled from a finished GLB colour map. Set Gap to 0 and Sky to 1 if the host has no scale crevice and visibility masks. Look returns metallic, roughness, coat and scale coverage. |
| WMDragonPalette | For custom red hide, yellow belly and grey horn inputs. Select blue, black or gold with 0, 1 or 2. The embedded GLB colour maps already have their palette baked in. |
| WMDragonNormal | Combine signed tangent-space normals for the base shape and the fine scales. |
| WMDragonEye | Set inner and outer iris colours. Use the original local mesh coordinates before skinning. |
| WMRestWeights | Drive the coiled model's three morph targets. Use periods of 12.5 and 19 seconds for Black or 9.5 and 13 seconds for Golden. |
| WMDragonOffset | Apply breathing and lid displacement to custom geometry. Supply the bind pose, normal, full lid displacement and arc amplitude. The resting GLBs already contain these displacements. |

For the rigged dragon shader, Rest is the unskinned position in centimetres, X forward, Y left and Z up. Before applying the GLB hierarchy, map the local position p to float3(p.x, -p.z, p.y). A host that bakes the transform into metres must also multiply by 100. Preserve the bind coordinates to keep scales from sliding during wing movement. The shader compiled in DirectX Shader Model 6 vertex and pixel harnesses. Test blending and normal orientation in your own engine.

## Animate a wing

[wingbeat.py](wingbeat.py) uses only Python 3. Run from the repository root.

```sh
python generators/wingbeat.py --steps 120
python generators/wingbeat.py --side -1 --steps 120
```

Each command prints CSV. Phase 0 and 1 are the same pose. Use only one endpoint when looping. Sample the base animation at clip_phase, then add the angle offsets in degrees to the corresponding joints. Pick the side sign that lifts each wing on your rig. Inward folding uses local axes on each side. The eight poses behind the curves were authored for our game. These curves do not include navigation, collision or blending between flight modes.

[Reference CSV](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/dragon/wingbeat.csv) · [Ember rig and clips](https://fedefirefox.github.io/wingmates/catalogue/?asset=ember)

## Make surface maps

Use a Python 3 environment with NumPy, SciPy and Pillow. Give each command a fresh output path.

```sh
python generators/wing_mask.py vessels.png
python generators/materials.py iron-surfaces iron
python generators/materials.py terrain-surfaces all
```

The [wing mask](wing_mask.py) uses red for large vessels and green for fine branches. Read the channels as linear data. The [material generator](materials.py) writes 2048 × 2048 colour, normal and roughness maps for stone, slate, plaster, oak, rock, iron and earth. Select one name or all seven. Colour is sRGB. Check the normal map's green channel against the target engine. The campsite atlases use separate sourced inputs.

## Shade scales

[ember-grain.hlsl](ember-grain.hlsl) takes rest and world positions in centimetres. Supply an orthonormal tangent frame in world space and a tangent-space normal. Feed the result into the colour and roughness helpers. Test that grain remains attached during a flap. The helper was compiled in a DirectX pixel shader harness. GLB viewers use the simpler embedded materials.

[Shader integration and motion credits](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/dragon/README.md) · [Texture guide](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/blob/main/textures/README.md)

## Weathered edges

Place the overlay at the main mesh’s transform and turn off collision. The material name ends in Stone, Wood or Iron. Pick that pair of maps and sample both as linear data. Repeat along U every four metres for stone and wood, two for iron. Convert signed V to 0–1 with `0.5 + 0.5 * V`. The mask stores coverage in red, half the light multiplier in green and roughness in blue. Use the separate normal map in tangent space. [HLSL example](edge-wear.hlsl).

[Try the barn frame](https://fedefirefox.github.io/wingmates/catalogue/?asset=piece-039) or [browse all the new collections](../CATALOGUE.md#using-the-new-collections). The edge shader uses [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

## Dragon actions

Both downloads include the Blue Dragon at LOD2 so you can preview the actions immediately. Use the animation selector in your importer. To apply a clip to another compatible WingMates flight rig, match all 109 joints by name and keep the centimetre-to-metre parent. The resting dragons use a different setup.

- [Combat and flight at 60 fps](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/motion/dragon-combat.glb) includes Buffet, DiveHold, DiveIn, Pounce, PullOut, Snap, SwipeL, SwipeR, TailLash, TailSlam, TailWhip and Wingbeat.
- [Revised actions at 30 fps](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/resolve/main/motion/dragon-travel.glb) includes Bite, Claw, Fire, Fly, Land, Roar, Run, TailSweep, Takeoff and Walk. They adapt Daniel Gruginski’s CC0 motion. These ten names also occur in the standard flight set.

[Open the Blue Dragon in the catalogue](https://fedefirefox.github.io/wingmates/catalogue/?asset=blue-dragon).
