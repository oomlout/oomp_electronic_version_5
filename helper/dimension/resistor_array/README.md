# Resistor network outline

![Resistor network outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/resistor_array

Draw resistor network outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/resistor_array/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/resistor_array
python action_helper.py test dimension/resistor_array
python action_helper.py docs dimension/resistor_array
```

## Example input

```yaml
thing:
  dimensions_mm:
    height: 0.6
    length: 3.2
    width: 1.6
  id: electronic_resistor_array_4_x_0603_convex_0_ohm_8_pin
  manufacturer: UNI-ROYAL(Uniroyal Elec)
  part_number_manufacturer: 4D03WGJ0000T5E
  pins:
    pin_1:
      name: R1.1
      number: '1'
      type: passive
    pin_2:
      name: R2.1
      number: '2'
      type: passive
    pin_3:
      name: R3.1
      number: '3'
      type: passive
    pin_4:
      name: R4.1
      number: '4'
      type: passive
    pin_5:
      name: R4.2
      number: '5'
      type: passive
    pin_6:
      name: R3.2
      number: '6'
      type: passive
    pin_7:
      name: R2.2
      number: '7'
      type: passive
    pin_8:
      name: R1.2
      number: '8'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: resistor_array
  taxonomy_3: 4_x_0603_convex
  taxonomy_4: 0_ohm
  taxonomy_5: 8_pin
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["resistor_array"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Only draw the YC164 layout with the original manufacturer, part number, package and evidence checks. Other networks use the IC outline.

## Local dependencies

- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`helper/dimension/annotations.py`](../../../helper/dimension/annotations.py)
- [`helper/dimension/drawing.py`](../../../helper/dimension/drawing.py)
- [`helper/dimension/ic/working.py`](../../../helper/dimension/ic/working.py)
- [`helper/dimension/preview.py`](../../../helper/dimension/preview.py)
- [`helper/dimension/primitives.py`](../../../helper/dimension/primitives.py)
- [`helper/dimension/schematic.py`](../../../helper/dimension/schematic.py)
- [`helper/dimension/sheets.py`](../../../helper/dimension/sheets.py)
- [`helper/dimension/texts.py`](../../../helper/dimension/texts.py)
- [`helper/dimension/views.py`](../../../helper/dimension/views.py)
- [`working_svg.py`](../../../working_svg.py)
