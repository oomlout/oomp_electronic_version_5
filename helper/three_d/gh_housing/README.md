# Build a transient display mesh from a drawing-based JST GH housing STEP

![Build a transient display mesh from a drawing-based JST GH housing STEP](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/gh_housing

Inspect the gh housing display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/gh_housing/working.py`](working.py)
- [`helper/three_d/gh_housing/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/gh_housing
python action_helper.py test three_d/gh_housing
python action_helper.py docs three_d/gh_housing
```

## Example input

```yaml
part_id: electronic_connector_jst_gh_1_25_mm_pitch_housing_2_pin_white_jst_ghr_02v_s
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_gh_housing.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_gh_housing.py. Both sources must match the reviewed hash. Use parameters.json for the reviewed variant values. The saved preview illustrates the example.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_gh_housing.py`](../../../kicad_agents/display_model_gh_housing.py)
- [`helper/three_d/gh_housing/parameters.json`](../../../helper/three_d/gh_housing/parameters.json)
- [`parts_source/electronic_connector_jst_gh_1_25_mm_pitch_housing_2_pin_white_jst_ghr_02v_s/model_3d.step`](../../../parts_source/electronic_connector_jst_gh_1_25_mm_pitch_housing_2_pin_white_jst_ghr_02v_s/model_3d.step)
