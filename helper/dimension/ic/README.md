# IC, diode and transistor outline

![IC, diode and transistor outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/ic

Draw ic, diode and transistor outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/ic/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/ic
python action_helper.py test dimension/ic
python action_helper.py docs dimension/ic
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 10.0
    width: 5.0
  id: electronic_ic_amplifier_dual_jfet_input_operational_amplifier_dip_8_texas_instruments_lf353p
  manufacturer: Texas Instruments
  part_number_manufacturer: LF353P
  taxonomy_1: electronic
  taxonomy_14: texas_instruments
  taxonomy_15: lf353p
  taxonomy_2: ic
  taxonomy_3: amplifier
  taxonomy_4: dual_jfet_input_operational_amplifier
  taxonomy_5: dip_8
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["ic", "diode", "transistor"]}}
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
