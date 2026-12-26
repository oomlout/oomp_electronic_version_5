# Drawing-based side-detail draft for Harwin M20-106XX00 housings

![Drawing-based side-detail draft for Harwin M20-106XX00 housings](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/harwin_housing_detail

Inspect the harwin housing detail display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/harwin_housing_detail/working.py`](working.py)
- [`helper/three_d/harwin_housing_detail/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/harwin_housing_detail
python action_helper.py test three_d/harwin_housing_detail
python action_helper.py docs three_d/harwin_housing_detail
```

## Example input

```yaml
part_id: electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_harwin_housing_detail.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_harwin_housing_detail.py. Both sources must match the reviewed hash. Use parameters.json for the reviewed variant values. The geometry preview uses neutral studio materials for comparison. It does not establish the production finish.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_harwin_housing_detail.py`](../../../kicad_agents/display_model_harwin_housing_detail.py)
- [`helper/three_d/harwin_housing_detail/parameters.json`](../../../helper/three_d/harwin_housing_detail/parameters.json)
- [`parts_source/electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100/model_3d.step`](../../../parts_source/electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100/model_3d.step)
