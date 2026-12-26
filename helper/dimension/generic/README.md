# Generic placeholder outline

![Generic placeholder outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/generic

Draw a symbolic body when no package or family geometry is available.

Avoid when a measured or family-specific drawing is required.

## Source files relative to the project root

- [`helper/dimension/generic/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/generic
python action_helper.py test dimension/generic
python action_helper.py docs dimension/generic
```

## Example input

```yaml
thing:
  dimensions_mm:
    length: 1.0
    width: 0.5
  id: electronic_fuse_0402_resettable
  manufacturer: R+O
  part_number_manufacturer: SMD0402-004-12
  pins:
    pin_1:
      name: '~'
      number: '1'
      type: passive
    pin_2:
      name: '~'
      number: '2'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: fuse
  taxonomy_3: '0402'
  taxonomy_4: resettable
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
{"default": true}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

This rounded rectangle is a symbolic placeholder. It gives no mechanical dimensions. Supply a reviewed package drawing or add a family helper for physical detail.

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
