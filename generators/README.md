# WingMates generators and shader source

[Search the catalogue](https://fedefirefox.github.io/wingmates/catalogue/) · [Asset index](../CATALOGUE.md) · [Download the collection](https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets) · [Play and support the game](https://fedefirefox96.itch.io/wings-of-alagaesia)

The original files in this directory are licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit WingMates, link the source and license, and indicate changes. Commercial use requires separate permission. The repository's MIT license excludes this directory. External libraries keep their own licenses.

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
