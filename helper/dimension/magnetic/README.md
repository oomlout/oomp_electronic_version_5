# Chip inductor and ferrite bead outline

![Chip inductor and ferrite bead outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/magnetic

Draw chip inductor and ferrite bead outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/magnetic/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/magnetic
python action_helper.py test dimension/magnetic
python action_helper.py docs dimension/magnetic
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 1.6
    width: 0.8
  id: electronic_ferrite_bead_0603_120_ohm_2_amp_murata_blm18pg121sn1d
  manufacturer: Murata Electronics
  part_number_manufacturer: BLM18PG121SN1D
  taxonomy_1: electronic
  taxonomy_14: murata
  taxonomy_15: blm18pg121sn1d
  taxonomy_2: ferrite_bead
  taxonomy_3: '0603'
  taxonomy_4: 120_ohm
  taxonomy_5: 2_amp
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["inductor", "ferrite_bead"]}}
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
- [`helper/dimension/resistor_smd/working.py`](../../../helper/dimension/resistor_smd/working.py)
- [`helper/dimension/schematic.py`](../../../helper/dimension/schematic.py)
- [`helper/dimension/sheets.py`](../../../helper/dimension/sheets.py)
- [`helper/dimension/texts.py`](../../../helper/dimension/texts.py)
- [`helper/dimension/views.py`](../../../helper/dimension/views.py)
- [`working_svg.py`](../../../working_svg.py)
