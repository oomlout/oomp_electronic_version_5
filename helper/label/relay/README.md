# Relay drawer label

![Relay drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/relay

Format identity and ratings for relay.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/relay/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/relay
python action_helper.py test label/relay
python action_helper.py docs label/relay
```

## Example input

```yaml
part:
  bip_39_3_word_space: cart theory season
  id: electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hf32f_012_zs3
  name_short: Relay HF32F/012-ZS3 THROUGH HOLE
  part_number_jlcpcb: C3633
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/4035-HF32F_012ZS3/C3633
  part_number_lcsc: C3633
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C3633.html
  part_number_manufacturer: HF32F/012-ZS3
  taxonomy_1: electronic
  taxonomy_14: hongfa
  taxonomy_15: hf32f_012_zs3
  taxonomy_2: relay
  taxonomy_3: through_hole
  taxonomy_4: 12_volt_coil
  taxonomy_5: spdt
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["relay"]}}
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
