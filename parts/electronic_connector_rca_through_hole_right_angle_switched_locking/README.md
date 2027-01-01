# Switched RCA jack, locking layout (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/rca/through_hole/right_angle/switched/README.md) · [At a glance](#at-a-glance) · [Files](#files)

Find this part by its short code **`65GG5O`** or the three words **oval during favorite**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check continuity with and without a plug and verify the staggered locking offsets. Exclude DC barrel orders.
- **board evidence** — SparkFun Mic Preamp J1 and MAX7456 J1/J2 carry signal on BREAK and ground on BARREL and SPRING. Original RCA_LOCK is in the generic POWER_JACK device set. Its PRT-00119 description is a DC barrel example, not evidence for an RCA order. No verified manufacturer choice. Find the BOM or measure the socket and confirm plug continuity before selecting a switched horizontal phono jack. Compare 9.8 &#x00D7; 10 body, 9.4 extension, two 2.1336 locator holes 8.5 apart, three 2.3 drills with locking offsets and rear tabs roughly &#x00B1;3.81 at 3.83 behind common. Verify which rear tab is the inserted signal and which shorts it when empty.
- **dimensions** — Board outline and drills from RCA_LOCK. Height, barrel diameter and contact shape estimated.
- **land pattern** — See ranked_intake --batch 601_1100 669 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 669. Approximate illustration only.
- **orientation** — BREAK carries signal. BARREL and SPRING are grounded on these boards.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 669, J1, J2. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_rca_through_hole_right_angle_switched_locking` |
| Type | Connector |
| Package / style | rca |
| Outline | 10 &#x00D7; 9.8 mm |





## Engineering drawings


[![Switched RCA jack, locking layout (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Check continuity with and without a plug and verify the staggered locking offsets. Exclude DC barrel orders.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 10 mm |
| Locator Drill | 2.1336 mm |
| Locator Spacing | 8.5 mm |
| Projection | 9.4 mm |
| Terminal Drill | 2.3 mm |
| Width | 9.8 mm |











## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_rca_through_hole_right_angle_switched_locking)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `rca` |
| 4 | `through_hole` |
| 5 | `right_angle` |
| 6 | `switched` |
| 7 | `locking` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_rca_through_hole_right_angle_switched_locking)



[Browse this category](../../navigation/electronic/connector/rca/through_hole/right_angle/switched/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).