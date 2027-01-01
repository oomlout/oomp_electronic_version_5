# Shallow microSD friction socket with detect (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/micro_sd/surface_mount/8_pin/friction_fit/card_detect/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`7W0QMN`** or the three words **sketch nominee rebuild**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check switch state, common contact, shell clearance and card travel. Exclude push-push sockets.
- **board evidence** — Thing Plus RP2350 J6 CONN-20948. SparkFun guide and assembled underside photo saved in evidence/766. Friction-fit microSD, MR0 on board. No readable order on shell. EAGLE MICROSD_ATOM body 11.25 &#x00D7; 6.00, nine 0.5 &#x00D7; 1 rear pads including SD_DET 9 between 5 and 4 at X +0.20, shield lands 0.95 &#x00D7; 1.2 at &#x00B1;5.1, &#x00B1;2.225 all GND, no pegs. Need exact ATOM order, drawing, height and switch common/state. Exclude ATOM MR01A-01239 push-push, Molex 104031-0811 and Hirose DM3D-SF with different depth and switch lands.
- **dimensions** — Body outline and lands from MICROSD_ATOM. Height and internal leaf shapes estimated.
- **land pattern** — See ranked_intake --batch 601_1100 766 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 766. Approximate illustration only.
- **orientation** — Underside of board. Detect pad 9 between 5 and 4. Four grounded shield lands.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 766, J6. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_micro_sd_surface_mount_8_pin_friction_fit_card_detect_6_mm_depth` |
| Type | Connector |
| Package / style | micro sd |
| Outline | 6 &#x00D7; 11.25 mm |





## Engineering drawings


[![Shallow microSD friction socket with detect (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Check switch state, common contact, shell clearance and card travel. Exclude push-push sockets.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Land Length | 1 mm |
| Land Width | 0.5 mm |
| Length | 6 mm |
| Shield Spacing X | 10.2 mm |
| Shield Spacing Y | 4.45 mm |
| Width | 11.25 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_micro_sd_surface_mount_8_pin_friction_fit_card_detect_6_mm_depth)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `micro_sd` |
| 4 | `surface_mount` |
| 5 | `8_pin` |
| 6 | `friction_fit` |
| 7 | `card_detect` |
| 8 | `6_mm_depth` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_micro_sd_surface_mount_8_pin_friction_fit_card_detect_6_mm_depth)



[Browse this category](../../navigation/electronic/connector/micro_sd/surface_mount/8_pin/friction_fit/card_detect/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).