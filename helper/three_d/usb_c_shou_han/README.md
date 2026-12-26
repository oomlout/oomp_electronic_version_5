# Drawing-based, display-only SHOU HAN TYPE-C 16PIN 2MD(073) draft

![Drawing-based, display-only SHOU HAN TYPE-C 16PIN 2MD(073) draft](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/usb_c_shou_han

Inspect the usb c shou han display model.

Avoid when the model, evidence or variant differs from the recipe.

## Source files relative to the project root

- [`helper/three_d/usb_c_shou_han/working.py`](working.py)
- [`helper/three_d/usb_c_shou_han/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/usb_c_shou_han
python action_helper.py test three_d/usb_c_shou_han
python action_helper.py docs three_d/usb_c_shou_han
```

## Example input

```yaml
part_id: electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073
```

## Expected result

Material triangle counts and raw geometry bounds in millimetres.

## Parameters

- part_id (string, required) Exact part ID from the reviewed recipe list.

## Selection

```json
{"fields": {"model_source": ["kicad_agents/display_model_usb_c_shou_han.py"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The active shape is in geometry.py. Inspect it with the intake CAD Python. The recipe pins the historical file kicad_agents/display_model_usb_c_shou_han.py. Both sources must match the reviewed hash. The geometry preview uses neutral studio materials for comparison. It does not establish the production finish.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`source_file/display_render/recipes.json`](../../../source_file/display_render/recipes.json)
- [`kicad_agents/display_model_usb_c_shou_han.py`](../../../kicad_agents/display_model_usb_c_shou_han.py)
