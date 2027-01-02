# Capacitor drawer label

![Capacitor drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/capacitor

Format identity and ratings for capacitor.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/capacitor/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/capacitor
python action_helper.py test label/capacitor
python action_helper.py docs label/capacitor
```

## Example input

```yaml
part:
  bip_39_4_word_space: mind uncle impulse harsh
  md5_6_alpha_upper: 5I1LDK
  electrical:
    capacitance: 100 nF (104)
    dielectric: X7R
    polarized: false
    rated_voltage: 50 V
    temperature_characteristic: +-15% over the operating range (X7R)
    temperature_range: -55 to +125 C
    tolerance: +-10%
  id: electronic_capacitor_0603_100_nano_farad
  name_short: Capacitor 100 nF 0603
  part_number_jlcpcb: C14663
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/YAGEO-CC0603KRX7R9BB104/C14663
  part_number_lcsc: C14663
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C14663.html
  part_number_manufacturer: CC0603KRX7R9BB104
  pins:
    pin_1:
      name: '1'
      number: '1'
      type: passive
    pin_2:
      name: '2'
      number: '2'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: capacitor
  taxonomy_3: '0603'
  taxonomy_4: 100_nano_farad
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["capacitor"]}}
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
