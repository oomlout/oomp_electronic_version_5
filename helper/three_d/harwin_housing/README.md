# Original Harwin housing

![Original Harwin housing](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/harwin_housing

Compare the original single-position housing with its detailed replacement.

Avoid when choosing a new catalogue model or manufacturing a part.

## Source files relative to the project root

- [`helper/three_d/harwin_housing/working.py`](working.py)
- [`helper/three_d/harwin_housing/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/harwin_housing
python action_helper.py test three_d/harwin_housing
python action_helper.py docs three_d/harwin_housing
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
- [`kicad_agents/display_model_harwin_housing.py`](../../../kicad_agents/display_model_harwin_housing.py)
- [`helper/three_d/reviewed.py`](../../../helper/three_d/reviewed.py)
- [`parts_source/electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100/model_3d.step`](../../../parts_source/electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100/model_3d.step)
