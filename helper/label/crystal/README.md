# Crystal drawer label

![Crystal drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/crystal

Format identity and ratings for crystal.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/crystal/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/crystal
python action_helper.py test label/crystal
python action_helper.py docs label/crystal
```

## Example input

```yaml
part:
  bip_39_4_word_space: prepare stuff project clap
  md5_6_alpha_upper: 6MRJMS
  id: electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd
  name_short: Crystal 26 MHz 20 pF 2016 4-pin
  pins:
    pin_1:
      name: '1'
      number: '1'
      type: signal
    pin_2:
      name: '2'
      number: '2'
      type: signal
    pin_3:
      name: '3'
      number: '3'
      type: signal
    pin_4:
      name: '4'
      number: '4'
      type: signal
  taxonomy_1: electronic
  taxonomy_14: txc
  taxonomy_15: nx3225gd
  taxonomy_2: crystal
  taxonomy_3: '2016'
  taxonomy_4: surface_mount
  taxonomy_5: 4_pin
  taxonomy_6: 26_mhz
  taxonomy_7: 20_pf
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["crystal"]}}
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
