# Radial capacitor studio

![Radial capacitor studio](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# render/radial

Select sleeve, ink and polarity stripe colours for the radial capacitor scene.

Avoid when the part uses the flat package studio.

## Source files relative to the project root

- [`helper/render/radial/working.py`](working.py)
- [`helper/render/radial/scene.py`](scene.py)
- [`helper/render/radial/sleeve.py`](sleeve.py)
- [`helper/render/radial/textures.py`](textures.py)

## Run from the repository root

```sh
python action_helper.py example render/radial
python action_helper.py test render/radial
python action_helper.py docs render/radial
```

## Example input

```yaml
palette: black_white
```

## Expected result

Linear RGB values for the body, text, stripe and marks.

## Parameters

- palette (string, required, choices ['black_white', 'black_gold', 'green_gold']) Reviewed radial palette.

## Selection

```json
{"fields": {"studio_type": ["radial"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Sleeve geometry and UV coordinates live in sleeve.py. The cylindrical texture and scene use the standard STEP and font helpers. The saved preview is a catalogue example.

## Local dependencies

- [`helper/render/studio/textures.py`](../../../helper/render/studio/textures.py)
- [`helper/render/studio/scene.py`](../../../helper/render/studio/scene.py)
- [`helper/render/studio/markings.py`](../../../helper/render/studio/markings.py)
- [`helper/three_d/kicad_step/step.py`](../../../helper/three_d/kicad_step/step.py)
- [`source_file/display_render/studio.json`](../../../source_file/display_render/studio.json)
- [`kicad_agents/display_render_radial.py`](../../../kicad_agents/display_render_radial.py)
