# Switch drawer label

![Switch drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/switch

Format identity and ratings for switch.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/switch/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/switch
python action_helper.py test label/switch
python action_helper.py docs label/switch
```

## Example input

```yaml
part:
  bip_39_4_word_space: mad chronic rocket snow
  md5_6_alpha_upper: 57Q4UQ
  electrical:
    actuator: 2.54mm 24V 25mA 8 Black SPST Slide, Rocked SMD,P=2.54mm DIP Switches
      ROHS
    circuit: SPST
    current_rating: 25mA
    device_type: slide DIP switch
    operating_temperature: -30 to +85 C
    positions: 08
    voltage_rating: 24V
  id: electronic_switch_dip_switch_surface_mount_spst_8_position_raised_actuator_cixi_tonver_had_08hwag_r
  name_short: Switch HAD-08HWAG-R DIP SWITCH
  part_number_jlcpcb: C4682
  part_number_jlcpcb_url: https://jlcpcb.com/partdetail/Cixi_TonverElec-HAD_08HWAGR/C4682
  part_number_lcsc: C4682
  part_number_lcsc_url: https://www.lcsc.com/product-detail/C4682.html
  part_number_manufacturer: HAD-08HWAG-R
  pins:
    pin_1:
      name: '1'
      number: '1'
      type: passive
    pin_10:
      name: '10'
      number: '10'
      type: passive
    pin_11:
      name: '11'
      number: '11'
      type: passive
    pin_12:
      name: '12'
      number: '12'
      type: passive
    pin_13:
      name: '13'
      number: '13'
      type: passive
    pin_14:
      name: '14'
      number: '14'
      type: passive
    pin_15:
      name: '15'
      number: '15'
      type: passive
    pin_16:
      name: '16'
      number: '16'
      type: passive
    pin_2:
      name: '2'
      number: '2'
      type: passive
    pin_3:
      name: '3'
      number: '3'
      type: passive
    pin_4:
      name: '4'
      number: '4'
      type: passive
    pin_5:
      name: '5'
      number: '5'
      type: passive
    pin_6:
      name: '6'
      number: '6'
      type: passive
    pin_7:
      name: '7'
      number: '7'
      type: passive
    pin_8:
      name: '8'
      number: '8'
      type: passive
    pin_9:
      name: '9'
      number: '9'
      type: passive
  taxonomy_1: electronic
  taxonomy_14: cixi_tonver
  taxonomy_15: had_08hwag_r
  taxonomy_2: switch
  taxonomy_3: dip_switch
  taxonomy_4: surface_mount
  taxonomy_5: spst_8_position
  taxonomy_6: raised_actuator
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["switch"]}}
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
