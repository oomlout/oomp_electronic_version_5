# Drawing-based JST PH SM4 side-entry display geometry

![Drawing-based JST PH SM4 side-entry display geometry](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/jst_ph_sm4_side

Inspect the jst ph sm4 side display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/jst_ph_sm4_side/working.py`](working.py)
- [`helper/three_d/jst_ph_sm4_side/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/jst_ph_sm4_side
python action_helper.py test three_d/jst_ph_sm4_side
python action_helper.py docs three_d/jst_ph_sm4_side
```

## Example input

```yaml
part_id: electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_2_pin_jst_s2b_ph_sm4_tb
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_jst_ph_sm4_side.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_jst_ph_sm4_side.py. Both sources must match the reviewed hash. Use parameters.json for the reviewed variant values. The saved preview illustrates the example.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_jst_ph_sm4_side.py`](../../../kicad_agents/display_model_jst_ph_sm4_side.py)
- [`helper/three_d/jst_ph_sm4_side/parameters.json`](../../../helper/three_d/jst_ph_sm4_side/parameters.json)
