# DC-022B socket

![DC-022B socket](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/dc_022b

Build the nominal socket, nut, contacts and shaft flats.

Avoid when a production solid or a different socket is required.

## Source files relative to the project root

- [`helper/three_d/dc_022b/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/dc_022b
python action_helper.py test three_d/dc_022b
python action_helper.py docs three_d/dc_022b
```

## Example input

```yaml
{}
```

## Expected result

Mesh counts by material and the envelope including the nut.

## Parameters

No arguments.

## Selection

```json
{"ids": ["electronic_connector_dc_power_jack_2_1_mm_x_5_5_mm_panel_mount_solder_lug_switch_electronics_dc_022b"]}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Requires CadQuery in OOMP_INTAKE_CAD_PYTHON or the intake environment. Thread grooves and spring details are illustrative. Preview from the existing display render.

## Local dependencies

- [`helper/render/studio/scene.py`](../../../helper/render/studio/scene.py)
- [`helper/render/studio/textures.py`](../../../helper/render/studio/textures.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`kicad_agents/display_render.py`](../../../kicad_agents/display_render.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`working_oomp_populate_connector_dc_022b.py`](../../../working_oomp_populate_connector_dc_022b.py)
