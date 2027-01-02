# Resistor drawer label

![Resistor drawer label](examples/01_typical/preview.svg)
![Resistor drawer label](examples/02_axial/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/resistor

Format identity and ratings for resistor, resistor_array, potentiometer, ntc_thermistor.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/resistor/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/resistor
python action_helper.py test label/resistor
python action_helper.py docs label/resistor
```

## Example input

```yaml
part:
  bip_39_4_word_space: accuse later wise drift
  md5_6_alpha_upper: 2D9NBB
  id: electronic_resistor_0603_1000_ohm
  name_short: Resistor 1000 Ohm 0603
  part_number_jlcpcb: C21190
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/21904-0603WAF1001T5E/C21190
  part_number_lcsc: C21190
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C21190.html
  part_number_manufacturer: 0603WAF1001T5E
  taxonomy_1: electronic
  taxonomy_2: resistor
  taxonomy_3: '0603'
  taxonomy_4: 1000_ohm
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["resistor", "resistor_array", "potentiometer", "ntc_thermistor"]}}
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
