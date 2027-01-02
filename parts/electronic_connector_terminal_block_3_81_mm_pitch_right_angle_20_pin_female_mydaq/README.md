# myDAQ 20-position 3.81 mm right-angle PCB socket (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/terminal_block/3_81_mm_pitch/right_angle/20_pin/female/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`C87KUB`** or the three words **anger pig company**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm mating profile, pin length, electrical pairing of unrouted second row and ratings before use. Keep grounds distinct.
- **board evidence** — Rank 952 SparkFun DEV-10705 JP2 MYDAQ. Core Electronics kit photo shows green plug and 20 signals. Retired upstream schematic PDF link failed, local schematic and board checked. No order for bare terminal. Two rows of 20 holes, &#x00D8;1.2 on &#x00D8;2.1844. X nominal 4.6228 and 2.0828 offset alternately &#x00B1;0.1016 for friction. @1&#x2013;20 unrouted.
- **dimensions** — JP2 package layers 21/51 X &#x2212;7.9756 to +6.5278, Y &#x00B1;38.4949, PCB edge X &#x2212;1.27. Model estimates height, socket openings, contacts and 3 mm tails.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 952 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 952. Approximate display only.
- **orientation** — Top view mating end &#x2212;X, position 1 at bottom (+15 V), 20 top (+5 V). Top photo source_photo.jpg. Do not confuse the female plug with the myDAQ screw terminal.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 952, JP2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_terminal_block_3_81_mm_pitch_right_angle_20_pin_female_mydaq` |
| Type | Connector |
| Package / style | terminal block |
| Outline | 76.99 &#x00D7; 14.5034 mm |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | 1 +15V, 2 &#x2212;15V, 3 AGND_15V, 4 AO0, 5 AO1, 6 AGND_IO, 7 AI0+, 8 AI0&#x2212;, 9 AI1+, 10 AI1&#x2212; (symbol AN1&#x2212;), 11&#x2013;18 DIO0&#x2013;7, 19 DGND, 20 +5V. Board signals only. |





## Engineering drawings


[![myDAQ 20-position 3.81 mm right-angle PCB socket (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Confirm mating profile, pin length, electrical pairing of unrouted second row and ratings before use. Keep grounds distinct.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 3.81 mm |
| Contact Span | 72.39 mm |
| Drill | 1.2 mm |
| Estimated Body Height | 8 mm |
| Length | 76.99 mm |
| Overhang | 6.7056 mm |
| Row Spacing | 2.54 mm |
| Width | 14.5034 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_terminal_block_3_81_mm_pitch_right_angle_20_pin_female_mydaq)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `terminal_block` |
| 4 | `3_81_mm_pitch` |
| 5 | `right_angle` |
| 6 | `20_pin` |
| 7 | `female` |
| 8 | `mydaq` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_terminal_block_3_81_mm_pitch_right_angle_20_pin_female_mydaq)



[Browse this category](../../navigation/electronic/connector/terminal_block/3_81_mm_pitch/right_angle/20_pin/female/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).