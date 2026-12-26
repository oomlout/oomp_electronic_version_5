# Studio lighting and camera

![Studio lighting and camera](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# render/studio

Resolve camera settings for the standard material and lighting scene.

Avoid when the part requires a radial sleeve.

## Source files relative to the project root

- [`helper/render/studio/working.py`](working.py)
- [`helper/render/studio/markings.py`](markings.py)
- [`helper/render/studio/scene.py`](scene.py)
- [`helper/render/studio/textures.py`](textures.py)

## Run from the repository root

```sh
python action_helper.py example render/studio
python action_helper.py test render/studio
python action_helper.py docs render/studio
```

## Example input

```yaml
studio:
  exposure: 1.25
recipe:
  camera_direction:
  - 1.3
  - -2.4
  - 2.4
```

## Expected result

Studio settings with the validated direction, or None if invalid.

## Parameters

- studio (mapping, required) Existing studio settings.
- recipe (mapping, required) Reviewed recipe with optional camera_direction.

## Selection

```json
{"fields": {"studio_type": ["standard"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Camera selection runs in working.py. Scene lighting, materials, meshing and image finishing live in scene.py. See markings.py for the value codes and textures.py for lettering and colour bands. The helper test checks camera selection. The saved image is a preview.

## Local dependencies

- [`helper/three_d/kicad_step/orientation.py`](../../../helper/three_d/kicad_step/orientation.py)
- [`helper/three_d/kicad_step/step.py`](../../../helper/three_d/kicad_step/step.py)
- [`kicad_agents/display_render.py`](../../../kicad_agents/display_render.py)
- [`source_file/display_render/studio.json`](../../../source_file/display_render/studio.json)
