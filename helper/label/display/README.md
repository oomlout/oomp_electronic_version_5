# Display drawer label

![Display drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/display

Format identity and ratings for display.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/display/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/display
python action_helper.py test label/display
python action_helper.py docs label/display
```

## Example input

```yaml
part:
  bip_39_4_word_space: undo grab harbor control
  md5_6_alpha_upper: 98SRTA
  id: electronic_display_lcd_character_16_by_2_backlight_yellow
  name_short: Display XL-1608UYC-06 LCD
  part_number_lcsc: C965802
  part_number_manufacturer: XL-1608UYC-06
  pins:
    pin_1:
      name: VSS
      number: '1'
      type: power_in
    pin_10:
      name: DB3
      number: '10'
      type: bidirectional
    pin_11:
      name: DB4
      number: '11'
      type: bidirectional
    pin_12:
      name: DB5
      number: '12'
      type: bidirectional
    pin_13:
      name: DB6
      number: '13'
      type: bidirectional
    pin_14:
      name: DB7
      number: '14'
      type: bidirectional
    pin_15:
      name: A/VEE
      number: '15'
      type: power_in
    pin_16:
      name: K
      number: '16'
      type: power_in
    pin_2:
      name: VDD
      number: '2'
      type: power_in
    pin_3:
      name: VO
      number: '3'
      type: passive
    pin_4:
      name: RS
      number: '4'
      type: input
    pin_5:
      name: R/W
      number: '5'
      type: input
    pin_6:
      name: E
      number: '6'
      type: input
    pin_7:
      name: DB0
      number: '7'
      type: bidirectional
    pin_8:
      name: DB1
      number: '8'
      type: bidirectional
    pin_9:
      name: DB2
      number: '9'
      type: bidirectional
  taxonomy_1: electronic
  taxonomy_2: display
  taxonomy_3: lcd
  taxonomy_4: character
  taxonomy_5: 16_by_2
  taxonomy_6: backlight_yellow
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["display"]}}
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
