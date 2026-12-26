# Capacitor outline

![Capacitor outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/capacitor

Draw the capacitor body in component views.

Avoid when the drawing selection rules indicate a different package.

## Source files relative to the project root

- [`helper/dimension/capacitor/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/capacitor
python action_helper.py test dimension/capacitor
python action_helper.py docs dimension/capacitor
```

## Example input

```yaml
thing:
  dimensions_mm:
    height: 0.8
    length: 1.6
    width: 0.8
  id: electronic_capacitor_0603_100_nano_farad
  pins:
    pin_1:
      name: '1'
      number: '1'
      type: passive
    pin_2:
      name: '2'
      number: '2'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: capacitor
  taxonomy_3: '0603'
  taxonomy_4: 100_nano_farad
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["capacitor"]}}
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
- [`helper/dimension/resistor_smd/working.py`](../../../helper/dimension/resistor_smd/working.py)
- [`helper/dimension/schematic.py`](../../../helper/dimension/schematic.py)
- [`helper/dimension/sheets.py`](../../../helper/dimension/sheets.py)
- [`helper/dimension/texts.py`](../../../helper/dimension/texts.py)
- [`helper/dimension/views.py`](../../../helper/dimension/views.py)
- [`working_svg.py`](../../../working_svg.py)
