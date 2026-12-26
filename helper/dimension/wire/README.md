# Wire outline

![Wire outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/wire

Draw wire outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/wire/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/wire
python action_helper.py test dimension/wire
python action_helper.py docs dimension/wire
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 300
    width: 2.0
  id: electronic_wire_prototyping_jumper_aligator_clip_to_aligator_clip_300_mm_length_bundle_of_7
  taxonomy_1: electronic
  taxonomy_2: wire
  taxonomy_3: prototyping
  taxonomy_4: jumper
  taxonomy_5: aligator_clip
  taxonomy_6: to_aligator_clip
  taxonomy_7: 300_mm_length
  taxonomy_8: bundle_of_7
```

## Expected result

Width, height and SVG primitives appended to the drawing.

## Parameters

- thing (mapping, required) Populated taxonomy and geometry. The helper appends to svg_components.
- width (number, SVG units, default 22, min 0.001) Drawing width.
- height (number, SVG units, default 10, min 0.001) Drawing height.
- pos (array, optional) Optional drawing origin [x, y, z].

## Selection

```json
{"fields": {"drawing": ["standard"], "taxonomy_2": ["wire"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Compare the original outline primitives with test_working.py. The preview shows the dimensioned view with shared annotations.

## Local dependencies

- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`helper/dimension/annotations.py`](../../../helper/dimension/annotations.py)
- [`helper/dimension/drawing.py`](../../../helper/dimension/drawing.py)
- [`helper/dimension/preview.py`](../../../helper/dimension/preview.py)
- [`helper/dimension/primitives.py`](../../../helper/dimension/primitives.py)
- [`helper/dimension/schematic.py`](../../../helper/dimension/schematic.py)
- [`helper/dimension/sheets.py`](../../../helper/dimension/sheets.py)
- [`helper/dimension/texts.py`](../../../helper/dimension/texts.py)
- [`helper/dimension/views.py`](../../../helper/dimension/views.py)
- [`working_svg.py`](../../../working_svg.py)
