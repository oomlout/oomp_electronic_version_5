# Open jumper shunt

![Open jumper shunt](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/open_shunt

Check the open shunt envelope at either reviewed pitch.

Avoid when choosing a new catalogue model or manufacturing a part.

## Source files relative to the project root

- [`helper/three_d/open_shunt/working.py`](working.py)
- [`helper/three_d/open_shunt/geometry.py`](geometry.py)

## Run from the repository root

```sh
python action_helper.py example three_d/open_shunt
python action_helper.py test three_d/open_shunt
python action_helper.py docs three_d/open_shunt
```

## Example input

```yaml
pitch: 2.54
```

## Expected result

Mesh extent and triangle counts for the reference model.

## Parameters

- pitch (number, mm, required, choices [2.0, 2.54]) Contact spacing.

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
- [`kicad_agents/display_model_open_shunt.py`](../../../kicad_agents/display_model_open_shunt.py)
