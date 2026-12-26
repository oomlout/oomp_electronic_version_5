# Procedural low-profile HC-49US crystal for display, dimensions in mm

![Procedural low-profile HC-49US crystal for display, dimensions in mm](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/yxc_hc49us

Inspect the yxc hc49us display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/yxc_hc49us/working.py`](working.py)
- [`helper/three_d/yxc_hc49us/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/yxc_hc49us
python action_helper.py test three_d/yxc_hc49us
python action_helper.py docs three_d/yxc_hc49us
```

## Example input

```yaml
part_id: electronic_crystal_hc_49s_through_hole_2_pin_10_mhz_20_pf_60_ohm_esr
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_yxc_hc49us.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_yxc_hc49us.py. Both sources must match the reviewed hash. The saved preview illustrates the example.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_yxc_hc49us.py`](../../../kicad_agents/display_model_yxc_hc49us.py)
