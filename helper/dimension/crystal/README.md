# Crystal outline

![Crystal outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/crystal

Draw crystal outlines in component views.

Avoid when a reviewed package drawing has priority.

## Source files relative to the project root

- [`helper/dimension/crystal/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/crystal
python action_helper.py test dimension/crystal
python action_helper.py docs dimension/crystal
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 3.2
    width: 2.5
  id: electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf
  manufacturer: Yajingxin
  part_number_manufacturer: TAXM12M4RLBDDT2T
  taxonomy_1: electronic
  taxonomy_2: crystal
  taxonomy_3: '3225'
  taxonomy_4: surface_mount
  taxonomy_5: 4_pin
  taxonomy_6: 12_mhz
  taxonomy_7: 20_pf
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
{"fields": {"drawing": ["standard"], "taxonomy_2": ["crystal"]}}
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
