# Prototyping drawer label

![Prototyping drawer label](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/prototyping

Format identity and ratings for prototyping.

Avoid when a family has its own more specific label rule.

## Source files relative to the project root

- [`helper/label/prototyping/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/prototyping
python action_helper.py test label/prototyping
python action_helper.py docs label/prototyping
```

## Example input

```yaml
part:
  bip_39_3_word_space: road dial alien
  id: electronic_prototyping_breadboard_170_point_white_color
  name_short: Prototyping 170 Point White Color BREADBOARD
  taxonomy_1: electronic
  taxonomy_2: prototyping
  taxonomy_3: breadboard
  taxonomy_4: 170_point
  taxonomy_5: white_color
```

## Expected result

Text fields for the two existing drawer sizes.

## Parameters

- part (mapping, required) Populated part with taxonomy, identity and electrical data.

## Selection

```json
{"fields": {"taxonomy_2": ["prototyping"]}}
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
