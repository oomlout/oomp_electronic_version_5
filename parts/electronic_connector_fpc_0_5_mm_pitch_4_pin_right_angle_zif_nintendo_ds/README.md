# Nintendo DS touch screen ZIF connector (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/fpc/0_5_mm_pitch/4_pin/right_angle/zif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`6D7JGI`** or the three words **permit hidden achieve**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify flex side, tail thickness, anchor overlap, order and axis mapping before procurement.
- **board evidence** — SparkFun Nintendo DS breakout U$1 DS_TOUCH_CONNECTOR. https://core-electronics.com.au/nintendo-ds-touch-screen-connector.html identifies historical LCD-09105. SK Pang DS-CONN confirms 4-way 0.5 mm right-angle ZIF. NintendoDSTouchConnector.pdf at SparkFun and CDN both returned 404. Maker and contact side unresolved.
- **dimensions** — Layer 21 rear markers span 8.5. Estimate 5.5 depth and 2 height from latch photo. Signal lands 0.30 &#x00D7; 1.1 at y &#x2212;2.75 and anchors at &#x00B1;2.6, y &#x2212;0.2 in EAGLE.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 985 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 985. Approximate display only.
- **orientation** — Top view X1 at right rear, Y1 left rear. Cable enters from positive local Y. Black slider and ivory housing per LCD-09105 photograph.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 985, U$1. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_fpc_0_5_mm_pitch_4_pin_right_angle_zif_nintendo_ds` |
| Type | Connector |
| Package / style | fpc |
| Outline | 5.5 &#x00D7; 8.5 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | Y1 N$4 to JP1.1, X2 N$3 to JP1.2, Y2 N$2 to JP1.3, X1 N$1 to JP1.4. P$5 and P$6 mechanical, no nets. No contact ratings verified. |





## Engineering drawings


[![Nintendo DS touch screen ZIF connector (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Verify flex side, tail thickness, anchor overlap, order and axis mapping before procurement.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Anchor Length | 2.6 mm |
| Anchor Pitch | 5.2 mm |
| Anchor Width | 1.85 mm |
| Height | 2 mm |
| Length | 5.5 mm |
| Pitch | 0.5 mm |
| Width | 8.5 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| X1 | X1 | passive |
| X2 | X2 | passive |
| Y1 | Y1 | passive |
| Y2 | Y2 | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_fpc_0_5_mm_pitch_4_pin_right_angle_zif_nintendo_ds)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `fpc` |
| 4 | `0_5_mm_pitch` |
| 5 | `4_pin` |
| 6 | `right_angle` |
| 7 | `zif` |
| 8 | `nintendo_ds` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_fpc_0_5_mm_pitch_4_pin_right_angle_zif_nintendo_ds)



[Browse this category](../../navigation/electronic/connector/fpc/0_5_mm_pitch/4_pin/right_angle/zif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).