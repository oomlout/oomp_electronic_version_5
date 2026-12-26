# KiCad STEP geometry

![KiCad STEP geometry](examples/01_typical/preview.webp)
![KiCad STEP geometry](examples/02_axial/preview.webp)
![KiCad STEP geometry](examples/03_capacitor/preview.webp)
![KiCad STEP geometry](examples/04_header/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/kicad_step

Read a pinned KiCad model with its original colour regions.

Avoid when the source digest differs or a special adapter is needed.

## Source files relative to the project root

- [`helper/three_d/kicad_step/working.py`](working.py)
- [`helper/three_d/kicad_step/orientation.py`](orientation.py)
- [`helper/three_d/kicad_step/step.py`](step.py)

## Run from the repository root

```sh
python action_helper.py example three_d/kicad_step
python action_helper.py test three_d/kicad_step
python action_helper.py docs three_d/kicad_step
```

## Example input

```yaml
part_id: electronic_resistor_0603_1000_ohm
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact catalogue ID with a reviewed recipe.

## Selection

```json
{"fields": {"model_type": ["step"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Requires CadQuery in the intake environment. For STEP set OOMP_KICAD_3DMODEL_DIR if needed. Preview from the saved render. Matching source types indicate candidates. Only the examples have been checked here.

## Local dependencies

- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`kicad_agents/display_render.py`](../../../kicad_agents/display_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
