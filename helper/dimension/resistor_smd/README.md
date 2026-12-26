# SMD resistor outline

![SMD resistor outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/resistor_smd

Draw the SMD resistor body in component views.

Avoid when the drawing selection rules indicate a different package.

## Source files relative to the project root

- [`helper/dimension/resistor_smd/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/resistor_smd
python action_helper.py test dimension/resistor_smd
python action_helper.py docs dimension/resistor_smd
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 1.6
    width: 0.8
  id: electronic_resistor_0603_1000_ohm
  taxonomy_1: electronic
  taxonomy_2: resistor
  taxonomy_3: '0603'
  taxonomy_4: 1000_ohm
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
{"fields": {"drawing": ["chip"]}}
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
