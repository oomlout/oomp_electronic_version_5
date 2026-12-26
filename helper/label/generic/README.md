# Generic drawer label

![Generic drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/generic

Format remaining families using identity and available ratings.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/generic/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/generic
python action_helper.py test label/generic
python action_helper.py docs label/generic
```

## Example input

```yaml
part:
  bip_39_3_word_space: mention better solve
  id: electronic_battery_coin_cell_6_8_mm_maxell_ml414h
  name_short: Battery 6 8 Mm Maxell ML414H COIN CELL
  pins:
    pin_1:
      name: +
      number: '1'
      type: signal
    pin_2:
      name: '-'
      number: '2'
      type: signal
  taxonomy_1: electronic
  taxonomy_14: maxell
  taxonomy_15: ml414h
  taxonomy_2: battery
  taxonomy_3: coin_cell
  taxonomy_4: 6_8_mm
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"default": true}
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
