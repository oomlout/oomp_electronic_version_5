# Heatsink drawer label

![Heatsink drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/heatsink

Format identity and ratings for heatsink.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/heatsink/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/heatsink
python action_helper.py test label/heatsink
python action_helper.py docs label/heatsink
```

## Example input

```yaml
part:
  bip_39_4_word_space: sport fit tuna vital
  md5_6_alpha_upper: 87X17O
  id: electronic_heatsink_15_5_10_5_21_xsd_15_5_10_5_21
  name_short: Heatsink 15.5*10.5*21 15 5 10 5 21
  part_number_jlcpcb: C4649
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/XSD-15_5_10_521/C4649
  part_number_lcsc: C4649
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C4649.html
  part_number_manufacturer: 15.5*10.5*21
  taxonomy_1: electronic
  taxonomy_14: xsd
  taxonomy_15: '15_5_10_5_21'
  taxonomy_2: heatsink
  taxonomy_3: '15_5_10_5_21'
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["heatsink"]}}
```

## Verification

Changed · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Compare the primary line and ratings with the part record. Use Arial Narrow Bold. Check the four BIP39 words and six uppercase MD5 Alpha characters on both sizes. Report incomplete or conflicting fields. Earlier previews may still show the old identifiers.

## Local dependencies

- [`helper/label/common.py`](../../../helper/label/common.py)
- [`helper/label/layout.py`](../../../helper/label/layout.py)
- [`source_file/template_jinja/label_drawer/1_5x1.svg.j2`](../../../source_file/template_jinja/label_drawer/1_5x1.svg.j2)
- [`source_file/template_jinja/label_drawer/3x2.svg.j2`](../../../source_file/template_jinja/label_drawer/3x2.svg.j2)
- [`working_drawer_labels.py`](../../../working_drawer_labels.py)
