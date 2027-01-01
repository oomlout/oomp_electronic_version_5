# SparkFun Himax camera FPC05024-42201 dual-contact socket (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/fpc/0_5_mm_pitch/24_pin/right_angle/dual_contact/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`1EXGTK`** or the three words **cattle author impose**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check original dual-contact order, cable thickness, latch and pad overlap. Verify 1.8 V IO interface and conflicts with audio PCLK and D1 trigger.
- **board evidence** — SparkFun DEV-16400 J7 CAMERA-HIMAXFACEUP. EAGLE describes contacts both sides. Guide photo highlights J7. Same package name in transparent OLED library cites CONN-14195 but different pad names. Reject SparkFun COM-16305 Amphenol SFV bottom-only, p.3 outboard anchors 17.7 span and 1.5 signal lands. ATOM FPC05024-43200 listed bottom only.
- **dimensions** — Layer 51 body 14 &#x00D7; 2.9, height estimated 1.2. Lands 0.30 &#x00D7; 0.80, y +0.40 in EAGLE. Anchors at &#x00B1;6.75, y &#x2212;1.0.
- **land pattern** — Original lands via ranked_intake --batch 601_1100 972 --pads. No production footprint assigned.
- **marking** — No verified fixed lettering. Omit production text.
- **model reference** — kicad_agents/ranked_reference_models.py rank 972. Approximate display only.
- **orientation** — Local top view pin 1 upper right to 24 upper left, flex exits toward negative Y. J7 mounted R180, FACEUP camera. Dark rear bar per guide.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 972, J7. See queue/601_1100/research.json.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_fpc_0_5_mm_pitch_24_pin_right_angle_dual_contact_fpc05024_42201` |
| Type | Connector |
| Package / style | fpc |
| Outline | 2.9 &#x00D7; 14 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Pinout | Camera assignments per schematic only. 1,2,24 and mounting pads unconnected. 10,23 ground. 14,21 AVDD 3.3 V. 15 IOVDD 1.8 V. 8 shares I2S_SD, 18 shares D1. No socket ratings verified. |





## Engineering drawings


[![SparkFun Himax camera FPC05024-42201 dual-contact socket (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No manufacturer order verified. Check original dual-contact order, cable thickness, latch and pad overlap. Verify 1.8 V IO interface and conflicts with audio PCLK and D1 trigger.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Anchor Length | 3.75 mm |
| Anchor Span | 13.5 mm |
| Anchor Width | 1.1 mm |
| Contact Count | 24 mm |
| Estimated Height | 1.2 mm |
| Length | 2.9 mm |
| Pitch | 0.5 mm |
| Width | 14 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | passive |
| 2 | NC | passive |
| 3 | SDA | passive |
| 4 | SCL | passive |
| 5 | D5 | passive |
| 6 | D6 | passive |
| 7 | INT | passive |
| 8 | PCLK | passive |
| 9 | LVLD | passive |
| 10 | GND | passive |
| 11 | D0 | passive |
| 12 | D7 | passive |
| 13 | D4 | passive |
| 14 | AVDD | passive |
| 15 | IOVDD | passive |
| 16 | D2 | passive |
| 17 | MCLK | passive |
| 18 | TRIG | passive |
| 19 | FVLD | passive |
| 20 | D3 | passive |
| 21 | AVDD | passive |
| 22 | D1 | passive |
| 23 | GND | passive |
| 24 | NC | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_fpc_0_5_mm_pitch_24_pin_right_angle_dual_contact_fpc05024_42201)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `fpc` |
| 4 | `0_5_mm_pitch` |
| 5 | `24_pin` |
| 6 | `right_angle` |
| 7 | `dual_contact` |
| 8 | `fpc05024_42201` |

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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_fpc_0_5_mm_pitch_24_pin_right_angle_dual_contact_fpc05024_42201)



[Browse this category](../../navigation/electronic/connector/fpc/0_5_mm_pitch/24_pin/right_angle/dual_contact/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).