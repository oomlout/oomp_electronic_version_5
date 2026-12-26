# Dimensioned package outline

![Dimensioned package outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/package

Draw the dimensioned package body in component views.

Avoid when the drawing selection rules indicate a different package.

## Source files relative to the project root

- [`helper/dimension/package/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/package
python action_helper.py test dimension/package
python action_helper.py docs dimension/package
```

## Example input

```yaml
thing:
  dimensions_mm:
    height: 10.0
    length: 17.8
    width: 10.0
  id: electronic_connector_dc_power_jack_2_1_mm_x_5_5_mm_panel_mount_solder_lug_switch_electronics_dc_022b
  package_drawing:
    body:
    - 12.0
    - 10.0
    body_offset:
    - -2.9
    - 0
    overall:
    - 17.8
    - 10.0
    pins:
    - - '4'
      - right
      - 5.35
      - 2.65
      - 4.5
      - 0.8
    - - '5'
      - right
      - 6.0
      - -2.65
      - 5.8
      - 0.8
    side:
      body:
      - 10
      - 10
      circles:
      - - 0
        - 0
        - 4.45
      - - 0
        - 0
        - 2.8
      - - 0
        - 0
        - 1.05
      overall:
      - 10
      - 10
      pins: []
  pins:
    pin_4:
      name: Centre contact
      number: '4'
      type: passive
    pin_5:
      name: Sleeve contact
      number: '5'
      type: passive
  taxonomy_1: electronic
  taxonomy_14: switch_electronics
  taxonomy_15: dc_022b
  taxonomy_2: connector
  taxonomy_3: dc_power_jack
  taxonomy_4: 2_1_mm_x_5_5_mm
  taxonomy_5: panel_mount
  taxonomy_6: solder_lug
  pcb_mountable: false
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
{"fields": {"drawing": ["populated"]}}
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
