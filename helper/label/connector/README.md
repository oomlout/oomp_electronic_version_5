# Connector drawer label

![Connector drawer label](examples/01_typical/preview.svg)
![Connector drawer label](examples/02_dc_022b/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/connector

Format identity and ratings for connector.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/connector/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/connector
python action_helper.py test label/connector
python action_helper.py docs label/connector
```

## Example input

```yaml
part:
  bip_39_3_word_space: run detail scare
  id: electronic_connector_header_2_54_mm_pitch_through_hole_10_pin
  name_short: Connector Header 2.54-1*10P针
  part_number_lcsc: C57369
  part_number_manufacturer: 2.54-1*10P针
  taxonomy_1: electronic
  taxonomy_2: connector
  taxonomy_3: header
  taxonomy_4: 2_54_mm_pitch
  taxonomy_5: through_hole
  taxonomy_6: 10_pin
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["connector"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Compare the primary line, ratings and three-word code with the part record. Arial Narrow Bold is required. Check the six hexadecimal MD5 characters beside the BIP39 phrase on both sizes. The preview shows the 3x2 label.

## Local dependencies

- [`helper/label/common.py`](../../../helper/label/common.py)
- [`helper/label/layout.py`](../../../helper/label/layout.py)
- [`source_file/template_jinja/label_drawer/1_5x1.svg.j2`](../../../source_file/template_jinja/label_drawer/1_5x1.svg.j2)
- [`source_file/template_jinja/label_drawer/3x2.svg.j2`](../../../source_file/template_jinja/label_drawer/3x2.svg.j2)
- [`working_drawer_labels.py`](../../../working_drawer_labels.py)
