# Connector and USB outline

![Connector and USB outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/connector

Draw connector and usb outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/connector/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/connector
python action_helper.py test dimension/connector
python action_helper.py docs dimension/connector
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 14.3
    width: 10.6
  id: electronic_connector_usb_a_surface_mount_4_pin_shenzhen_jing_tuo_jin_electronics_912121a2023s10100
  part_number_manufacturer: 912-121A2023S10100
  pins:
    pin_1:
      name: vbus
      number: '1'
      type: power
    pin_2:
      name: usb_negative
      number: '2'
      type: signal
    pin_3:
      name: usb_positive
      number: '3'
      type: signal
    pin_4:
      name: gnd
      number: '4'
      type: power
    pin_5:
      name: shield
      number: '5'
      type: shield
    pin_6:
      name: shield
      number: '6'
      type: shield
  taxonomy_1: electronic
  taxonomy_14: shenzhen_jing_tuo_jin_electronics
  taxonomy_15: 912121a2023s10100
  taxonomy_2: connector
  taxonomy_3: usb_a
  taxonomy_4: surface_mount
  taxonomy_5: 4_pin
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["connector"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

USB A and C have dedicated geometry. Other styles retain their existing schematic representations. The through-hole header has its own helper.

## Local dependencies

- [`helper/catalogue.py`](../../../helper/catalogue.py)
- [`helper/dimension/annotations.py`](../../../helper/dimension/annotations.py)
- [`helper/dimension/drawing.py`](../../../helper/dimension/drawing.py)
- [`helper/dimension/header_2_54/working.py`](../../../helper/dimension/header_2_54/working.py)
- [`helper/dimension/preview.py`](../../../helper/dimension/preview.py)
- [`helper/dimension/primitives.py`](../../../helper/dimension/primitives.py)
- [`helper/dimension/schematic.py`](../../../helper/dimension/schematic.py)
- [`helper/dimension/sheets.py`](../../../helper/dimension/sheets.py)
- [`helper/dimension/texts.py`](../../../helper/dimension/texts.py)
- [`helper/dimension/views.py`](../../../helper/dimension/views.py)
- [`working_svg.py`](../../../working_svg.py)
