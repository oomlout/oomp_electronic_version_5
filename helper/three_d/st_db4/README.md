# Dimensioned display illustration of the ST DB4 DO-35 DIAC

![Dimensioned display illustration of the ST DB4 DO-35 DIAC](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/st_db4

Inspect the st db4 display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/st_db4/working.py`](working.py)
- [`helper/three_d/st_db4/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/st_db4
python action_helper.py test three_d/st_db4
python action_helper.py docs three_d/st_db4
```

## Example input

```yaml
part_id: electronic_diode_diac_do_35_stmicroelectronics_db4
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_st_db4.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_st_db4.py. Both sources must match the reviewed hash. The saved preview illustrates the example.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_st_db4.py`](../../../kicad_agents/display_model_st_db4.py)
