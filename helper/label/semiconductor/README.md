# Semiconductor drawer label

![Semiconductor drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/semiconductor

Format identity and ratings for ic, diode, transistor, sensor.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/semiconductor/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/semiconductor
python action_helper.py test label/semiconductor
python action_helper.py docs label/semiconductor
```

## Example input

```yaml
part:
  bip_39_3_word_space: reduce enact robust
  id: electronic_ic_amplifier_dual_jfet_input_operational_amplifier_dip_8_texas_instruments_lf353p
  name_short: IC LF353P DIP 8
  part_number_jlcpcb: C5207
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/TexasInstruments-LF353P/C5207
  part_number_lcsc: C5207
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C5207.html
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

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["ic", "diode", "transistor", "sensor"]}}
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
