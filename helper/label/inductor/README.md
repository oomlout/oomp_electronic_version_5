# Inductor drawer label

![Inductor drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/inductor

Format identity and ratings for inductor, ferrite_bead.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/inductor/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/inductor
python action_helper.py test label/inductor
python action_helper.py docs label/inductor
```

## Example input

```yaml
part:
  bip_39_3_word_space: voice rapid clap
  id: electronic_inductor_0603_10_micro_henry
  name_short: Inductor AHW1608FE100KTF 0603
  part_number_lcsc: C6808014
  part_number_manufacturer: AHW1608FE100KTF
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
  taxonomy_2: inductor
  taxonomy_3: '0603'
  taxonomy_4: 10_micro_henry
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["inductor", "ferrite_bead"]}}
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
