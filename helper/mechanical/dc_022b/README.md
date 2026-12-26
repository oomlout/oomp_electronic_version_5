# DC-022B panel cutout

![DC-022B panel cutout](examples/01_typical/preview.webp)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# mechanical/dc_022b

Draw the Switch Electronics socket, shaft flats and panel openings.

Avoid when the supplier or exact socket differs.

## Source files relative to the project root

- [`helper/mechanical/dc_022b/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example mechanical/dc_022b
python action_helper.py test mechanical/dc_022b
python action_helper.py docs mechanical/dc_022b
```

## Example input

```yaml
{}
```

## Expected result

An SVG mechanical sheet in millimetres.

## Parameters

No arguments.

## Selection

```json
{"ids": ["electronic_connector_dc_power_jack_2_1_mm_x_5_5_mm_panel_mount_solder_lug_switch_electronics_dc_022b"]}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Compare nominal shaft diameter 8 mm and 6.8 mm across flats. Check fit and tolerances before machining.

## Local dependencies

- [`working_oomp_populate_connector_dc_022b.py`](../../../working_oomp_populate_connector_dc_022b.py)
