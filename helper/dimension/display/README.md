# Display outline

![Display outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/display

Draw display outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/display/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/display
python action_helper.py test dimension/display
python action_helper.py docs dimension/display
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 80.0
    width: 36.0
  id: electronic_display_lcd_character_16_by_2_backlight_yellow
  manufacturer: XINGLIGHT
  part_number_manufacturer: XL-1608UYC-06
  pins:
    pin_1:
      name: VSS
      number: '1'
      type: power_in
    pin_10:
      name: DB3
      number: '10'
      type: bidirectional
    pin_11:
      name: DB4
      number: '11'
      type: bidirectional
    pin_12:
      name: DB5
      number: '12'
      type: bidirectional
    pin_13:
      name: DB6
      number: '13'
      type: bidirectional
    pin_14:
      name: DB7
      number: '14'
      type: bidirectional
    pin_15:
      name: A/VEE
      number: '15'
      type: power_in
    pin_16:
      name: K
      number: '16'
      type: power_in
    pin_2:
      name: VDD
      number: '2'
      type: power_in
    pin_3:
      name: VO
      number: '3'
      type: passive
    pin_4:
      name: RS
      number: '4'
      type: input
    pin_5:
      name: R/W
      number: '5'
      type: input
    pin_6:
      name: E
      number: '6'
      type: input
    pin_7:
      name: DB0
      number: '7'
      type: bidirectional
    pin_8:
      name: DB1
      number: '8'
      type: bidirectional
    pin_9:
      name: DB2
      number: '9'
      type: bidirectional
  taxonomy_1: electronic
  taxonomy_2: display
  taxonomy_3: lcd
  taxonomy_4: character
  taxonomy_5: 16_by_2
  taxonomy_6: backlight_yellow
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["display"]}}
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
