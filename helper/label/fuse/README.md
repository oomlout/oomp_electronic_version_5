# Fuse drawer label

![Fuse drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/fuse

Format identity and ratings for fuse.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/fuse/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/fuse
python action_helper.py test label/fuse
python action_helper.py docs label/fuse
```

## Example input

```yaml
part:
  bip_39_4_word_space: ozone door kidney coil
  md5_6_alpha_upper: 66OMLE
  id: electronic_fuse_0402_resettable
  name_short: Fuse SMD0402-004-12 0402
  part_number_lcsc: C48951238
  part_number_manufacturer: SMD0402-004-12
  pins:
    pin_1:
      name: '~'
      number: '1'
      type: passive
    pin_2:
      name: '~'
      number: '2'
      type: passive
  taxonomy_1: electronic
  taxonomy_2: fuse
  taxonomy_3: '0402'
  taxonomy_4: resettable
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["fuse"]}}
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
