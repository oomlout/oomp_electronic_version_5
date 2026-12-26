# 2.54 mm header outline

![2.54 mm header outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/header_2_54

Draw the 2.54 mm header body in component views.

Avoid when the drawing selection rules indicate a different package.

## Source files relative to the project root

- [`helper/dimension/header_2_54/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/header_2_54
python action_helper.py test dimension/header_2_54
python action_helper.py docs dimension/header_2_54
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 25.4
    width: 2.48
  id: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
  taxonomy_1: electronic
  taxonomy_2: connector
  taxonomy_3: header
  taxonomy_4: 2_54_mm_pitch
  taxonomy_5: through_hole
  taxonomy_6: 10_pin
```

## Expected result

The displayed width and height plus SVG primitives appended to the drawing.

## Parameters

- thing (mapping, required) Populated taxonomy and geometry. The helper appends to svg_components.
- width (number, SVG units, default 22, min 0.001) Drawing width.
- height (number, SVG units, default 10, min 0.001) Drawing height.
- pos (array, optional) Optional drawing origin [x, y, z].

## Selection

```json
{"fields": {"drawing": ["header_2_54"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Check the outline primitives against the original pilot. The preview shows the complete dimensioned view including shared annotations. Requires the project SVG environment.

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
