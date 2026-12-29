# Illustrative KT-3528 family LED with the measured package envelope

![Illustrative KT-3528 family LED with the measured package envelope](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/kento_3528r

Inspect the kento 3528r display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/kento_3528r/working.py`](working.py)
- [`helper/three_d/kento_3528r/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/kento_3528r
python action_helper.py test three_d/kento_3528r
python action_helper.py docs three_d/kento_3528r
```

## Example input

```yaml
part_id: electronic_led_3528_red_clear_hubei_kento_elec_3528_r
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_kento_3528r.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_kento_3528r.py. Both sources must match the reviewed hash. The saved preview illustrates the example.

The lens base now clears the cavity floor by 0.01 mm. The geometry check covers the 3.5 by 2.8 by 1.88 mm envelope and all four materials. The saved example predates the clearance change.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_kento_3528r.py`](../../../kicad_agents/display_model_kento_3528r.py)
