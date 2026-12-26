# Original 3 mm XINGLIGHT LED

![Original 3 mm XINGLIGHT LED](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/xinglight_radial_3mm

Inspect the early LED model for comparison with the corrected package.

Avoid when choosing a new catalogue model or manufacturing a part.

## Source files relative to the project root

- [`helper/three_d/xinglight_radial_3mm/working.py`](working.py)
- [`helper/three_d/xinglight_radial_3mm/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/xinglight_radial_3mm
python action_helper.py test three_d/xinglight_radial_3mm
python action_helper.py docs three_d/xinglight_radial_3mm
```

## Example input

```yaml
{}
```

## Expected result

Mesh extent and triangle counts for the reference model.

## Parameters

No arguments.

## Selection

```json
{}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Reference only. No active catalogue selection. Retained to reproduce the original geometry for comparison. The geometry preview uses neutral studio materials for comparison. It does not establish the production finish.

## Local dependencies

- [`kicad_agents/__init__.py`](../../../kicad_agents/__init__.py)
- [`helper/three_d/common.py`](../../../helper/three_d/common.py)
- [`kicad_agents/intake_render.py`](../../../kicad_agents/intake_render.py)
- [`kicad_agents/display_model_xinglight_radial_3mm.py`](../../../kicad_agents/display_model_xinglight_radial_3mm.py)
