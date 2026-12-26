# Dimensioned display illustration of NationStar NCD0805R1

![Dimensioned display illustration of NationStar NCD0805R1](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/nationstar_ncd0805r1

Inspect the nationstar ncd0805r1 display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/nationstar_ncd0805r1/working.py`](working.py)
- [`helper/three_d/nationstar_ncd0805r1/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/nationstar_ncd0805r1
python action_helper.py test three_d/nationstar_ncd0805r1
python action_helper.py docs three_d/nationstar_ncd0805r1
```

## Example input

```yaml
part_id: electronic_led_0805_red_clear_foshan_nationstar_optoelectronics_ncd0805r1
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_nationstar_ncd0805r1.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_nationstar_ncd0805r1.py. Both sources must match the reviewed hash. The saved preview illustrates the example.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_nationstar_ncd0805r1.py`](../../../kicad_agents/display_model_nationstar_ncd0805r1.py)
