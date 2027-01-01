# SD Sniffer integral SD card edge, nine fingers (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/sd_card/pcb_edge/9_contact/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`55B6NF`** or the three words **loop group taste**.






## Drawing and model handoff

- **assembly** — Hold assembly. Exclude U2 from BOM and stencil. Verify thickness, plating, insertion and VSS2 link SJ1 before fabrication.
- **board evidence** — SparkFun SD Sniffer TOL-11468 photos 02a/04a show a red PCB tongue, separate metal U1 socket on top. Schematic U2 SD_MMC_CARDSD_PCB and original layer 20 confirm integral edge. No discrete U2 socket. Finish unconfirmed.
- **dimensions** — Layer 20 width 24.13 to shoulder at 34.29, corner 3.81. Thickness assumed 1.6, finish and mask relief estimated.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 967 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 967. Approximate display only.
- **orientation** — MR270 on underside. Viewed from contact side, tip up, cut left. Order 9 1 2 3 4 5 6 7 8 from left. No paste or placement.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 967, U2. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_sd_card_pcb_edge_9_contact_sparkfun_sd_sniffer` |
| Type | Connector |
| Package / style | sd card |
| Outline | 34.29 &#x00D7; 24.13 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | 1 D3, 2 CMD, 3 GND, 4 VCC, 5 CLK, 6 VSS2 via SJ1.2, 7 D0, 8 D1, 9 D2. All to U1 and JP4. |





## Engineering drawings


[![SD Sniffer integral SD card edge, nine fingers (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Exclude U2 from BOM and stencil. Verify thickness, plating, insertion and VSS2 link SJ1 before fabrication.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Chamfer | 3.81 mm |
| Contacts | 9 mm |
| Estimated Thickness | 1.6 mm |
| Length | 34.29 mm |
| Width | 24.13 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CD/DAT3 | passive |
| 2 | CMD | passive |
| 3 | VSS1 | passive |
| 4 | VDD | passive |
| 5 | CLK | passive |
| 6 | VSS2 | passive |
| 7 | DAT0 | passive |
| 8 | DAT1 | passive |
| 9 | DAT2 | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_sd_card_pcb_edge_9_contact_sparkfun_sd_sniffer)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `sd_card` |
| 4 | `pcb_edge` |
| 5 | `9_contact` |
| 6 | `sparkfun_sd_sniffer` |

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
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_sd_card_pcb_edge_9_contact_sparkfun_sd_sniffer)



[Browse this category](../../navigation/electronic/connector/sd_card/pcb_edge/9_contact/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).