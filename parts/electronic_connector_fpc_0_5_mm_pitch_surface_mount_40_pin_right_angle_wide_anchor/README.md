# 40-way FPC socket, 22.8 mm anchor spacing (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/fpc/0_5_mm_pitch/surface_mount/40_pin/right_angle/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`1UUZ9P`** or the three words **convince skirt else**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm latch style, tail thickness and mating side. Compare the support polygons as well as mask openings.
- **board evidence** — MicroMod carrier J5 and J3 on second board, CONN-14082. The Sparkle FPC05040-17204.pdf link does not resolve. See evidence/682/reference.jpg and 4D panel.pdf pp. 4 and 10. Panel contacts run in reverse order to EAGLE, panel pin = 41 &#x2212; pad (SDI 2&#x2192;39, LEDA 33&#x2192;8, LEDK 34&#x2013;37&#x2192;7&#x2013;4). Establish contact face after folding. Both are mirrored with 40 lands 0.3 &#x00D7; 1.2 on 0.50 pitch, left 1. Body 23.5 &#x00D7; 4.9. Two layer 1 copper polygons 2 &#x00D7; 5.6, mask 2 &#x00D7; 2.2 at &#x00B1;11.4 and 3.15 from signal row, paste 1.8 &#x00D7; 2.0. FH12 MP &#x00B1;11.65 at 3.25 and rank 225 TE &#x00B1;11.42 at 1.70 differ. Need socket drawing with anchor spans, tail thickness, latch and contact side.
- **dimensions** — Body, pitch and support centres from board. Height and latch shape estimated.
- **land pattern** — See ranked_intake --batch 601_1100 682 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 682. Approximate illustration only.
- **orientation** — Mirrored board. Panel pin number equals 41 minus board pad. Check the folded tail.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 682, J3, J5. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_wide_anchor` |
| Type | Connector |
| Package / style | fpc |
| Outline | 4.9 &#x00D7; 23.5 mm |





## Engineering drawings


[![40-way FPC socket, 22.8 mm anchor spacing (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Confirm latch style, tail thickness and mating side. Compare the support polygons as well as mask openings.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Anchor Offset | 3.15 mm |
| Anchor Spacing | 22.8 mm |
| Contact Pitch | 0.5 mm |
| Contact Span | 19.5 mm |
| Length | 4.9 mm |
| Width | 23.5 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_wide_anchor)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `fpc` |
| 4 | `0_5_mm_pitch` |
| 5 | `surface_mount` |
| 6 | `40_pin` |
| 7 | `right_angle` |
| 8 | `wide_anchor` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_wide_anchor)



[Browse this category](../../navigation/electronic/connector/fpc/0_5_mm_pitch/surface_mount/40_pin/right_angle/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).