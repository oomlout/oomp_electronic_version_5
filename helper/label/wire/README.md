# Wire drawer label

![Wire drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/wire

Format identity and ratings for wire.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/wire/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/wire
python action_helper.py test label/wire
python action_helper.py docs label/wire
```

## Example input

```yaml
part:
  bip_39_4_word_space: primary drip atom ladder
  md5_6_alpha_upper: 6NPT0A
  id: electronic_wire_prototyping_jumper_aligator_clip_to_aligator_clip_300_mm_length_bundle_of_7
  name_short: Wire Jumper Aligator Clip To Aligator Clip 300 Mm Length Bundle Of 7
    PROTOTYPING
  taxonomy_1: electronic
  taxonomy_2: wire
  taxonomy_3: prototyping
  taxonomy_4: jumper
  taxonomy_5: aligator_clip
  taxonomy_6: to_aligator_clip
  taxonomy_7: 300_mm_length
  taxonomy_8: bundle_of_7
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["wire"]}}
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
