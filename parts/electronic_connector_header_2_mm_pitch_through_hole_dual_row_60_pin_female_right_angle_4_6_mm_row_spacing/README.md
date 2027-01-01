# 60-way right-angle socket, 4.6 mm row spacing (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/header/2_mm_pitch/through_hole/dual_row/60_pin/female/right_angle/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`3PQ1FE`** or the three words **actor chief foil**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify mating height and staggered tails. Ordinary 2 mm row spacing cannot fit.
- **board evidence** — Flying Jalapeno JP4, CONN-13106. SparkFun assembled photo and guide saved in evidence/767 confirm low-profile edge-facing female connector plus two separate green FJ brackets. Current board uses 2 &#x00D7; 30, 2.00 mm pitch, rows 4.60 mm apart at 0.85 and 5.45 mm from edge, &#x00D8;0.80 leads. Sequential rows 1&#x2013;30 and 31&#x2013;60. The &#x00D8;2.794 holes at &#x00B1;33.655 are for the brackets. GitHub README mentions older 2/18 header. Standard KiCad PinSocket_2x30_P2.00mm_Horizontal places rows 2 mm apart. Need exact split-tail drawing and mating height before substitution.
- **dimensions** — Board hole centres and edge distances measured. Estimated receptacle envelope and tail bends. Brackets excluded.
- **land pattern** — See ranked_intake --batch 601_1100 767 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 767. Approximate illustration only.
- **orientation** — Edge facing. Number rows 1 to 30 and 31 to 60. Bracket holes belong to separate brackets.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 767, JP4. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_header_2_mm_pitch_through_hole_dual_row_60_pin_female_right_angle_4_6_mm_row_spacing` |
| Type | Connector |
| Package / style | header |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Verify mating height and staggered tails. Ordinary 2 mm row spacing cannot fit.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Drill | 0.8 mm |
| Contact Pitch | 2 mm |
| Contact Span | 58 mm |
| Front Setback | 0.85 mm |
| Rear Setback | 5.45 mm |
| Row Spacing | 4.6 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_header_2_mm_pitch_through_hole_dual_row_60_pin_female_right_angle_4_6_mm_row_spacing)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `header` |
| 4 | `2_mm_pitch` |
| 5 | `through_hole` |
| 6 | `dual_row` |
| 7 | `60_pin` |
| 8 | `female` |
| 9 | `right_angle` |
| 10 | `4_6_mm_row_spacing` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_header_2_mm_pitch_through_hole_dual_row_60_pin_female_right_angle_4_6_mm_row_spacing)



[Browse this category](../../navigation/electronic/connector/header/2_mm_pitch/through_hole/dual_row/60_pin/female/right_angle/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).