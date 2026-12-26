# LED outline

![LED outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/led

Draw the LED body in component views.

Avoid when the drawing selection rules indicate a different package.

## Source files relative to the project root

- [`helper/dimension/led/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/led
python action_helper.py test dimension/led
python action_helper.py docs dimension/led
```

## Example input

```yaml
thing:
  dimensions_mm:
    height: 1.88
    length: 3.5
    width: 2.8
  id: electronic_led_3528_red_clear_hubei_kento_elec_3528_r
  pins:
    pin_1:
      name: A
      number: '1'
      type: passive
    pin_2:
      name: K
      number: '2'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: led
  taxonomy_3: '3528'
  taxonomy_4: red
  taxonomy_5: clear
  taxonomy_6: hubei_kento_elec
  taxonomy_7: 3528_r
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["led"]}}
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
