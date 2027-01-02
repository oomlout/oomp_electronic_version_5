# Led drawer label

![Led drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/led

Format identity and ratings for led.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/led/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/led
python action_helper.py test label/led
python action_helper.py docs label/led
```

## Example input

```yaml
part:
  bip_39_4_word_space: daring whip guess order
  md5_6_alpha_upper: 264P9Y
  electrical:
    forward_current: see live listing
    forward_voltage: 2.2V
    led_color: red (624nm)
    luminous_intensity: 145mcd~300mcd
    operating_temperature: see live listing
    polarized: true
    power_dissipation: see live listing
    reverse_voltage: see live listing
    viewing_angle: 120°
  id: electronic_led_3528_red_clear_hubei_kento_elec_3528_r
  name_short: LED 3528R 3528
  part_number_jlcpcb: C2305
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/Hubei_KENTOElec-3528R/C2305
  part_number_lcsc: C2305
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C2305.html
  part_number_manufacturer: 3528R
  pins:
    pin_1:
      name: A
      number: '1'
      type: passive
    pin_2:
      name: K
      number: '2'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: led
  taxonomy_3: '3528'
  taxonomy_4: red
  taxonomy_5: clear
  taxonomy_6: hubei_kento_elec
  taxonomy_7: 3528_r
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["led"]}}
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
