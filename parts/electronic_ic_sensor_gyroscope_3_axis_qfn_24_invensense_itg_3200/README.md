# InvenSense ITG-3200 three-axis digital gyroscope, QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gyroscope_3_axis/qfn_24/invensense/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4CBQ2R`** or the three words **hungry fan name**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check top GND pour, mask and stencil for dry centre. Confirm VLOGIC &#x2264; VDD, axis orientation, CLKIN grounded, and reserved pins 6/7/19/21/22 open. Verify X7R &#x00B1;10% capacitors. C5 must be 2.2 nF 50 V, C4 100 nF 2 V, VDD 100 nF 4 V and VLOGIC 10 nF 4 V per p. 14. Verify preliminary data against fitted revision. Rev 1.7 p. 26 requires a dry exposed pad, no traces or vias beneath it, ground-plane shielding and at least 6 mm from high-force components. No top tracks or vias were found under the exposed pad. Check shielding over bottom-layer 3.3 V and SCL before releasing this board.
- **board evidence** — SparkFun IMU Digital Combo Board U3 R90. ITG-32001:1 is ITG-3200 with EAGLE package option 1:1. CLKIN 1, AD0 9, RESV-G 11 and GND 18 grounded. VLOGIC 8 and VDD 13 at +3.3 V. REGOUT 10 to C4 100 nF on N$3, INT 12 to INT0, CPOUT 20 to C5 2.2 nF on N$2, 23/24 SCL/SDA. Check top GND polygon under sensor.
- **dimensions** — 4.00 square &#x00B1;0.10, height 0.90 &#x00B1;0.05. Bottom view p. 30 D2 3.00 and E2 2.80. Terminal width 0.25, length 0.40 top and bottom or 0.35 left and right, pitch 0.50 mm.
- **land pattern** — EAGLE has 24 oval lands 0.889 &#x00D7; 0.2794 on variable 0.500 and 0.5254 pitch, &#x00B1;2.0762 centre offset except pin 4 at &#x2212;2.1016. KiCad InvenSense 0.85 &#x00D7; 0.30 at &#x00B1;1.95, pitch 0.50. No centre land. Keep exposed die pad unsoldered per p. 34.
- **marking** — Page 31 &#x00A7;9.3 specifies InvenSense above ITG-3200, index upper left. Omit lot, foundry, vendor, year, work week and revision.
- **model reference** — Reuse the 4 &#x00D7; 4 QFN display outline checked against p. 30, 3.00 &#x00D7; 2.80 exposed pad with 0.16 pin-one chamfer. Lead radii and index illustrative.
- **orientation** — Pin 1 CLKIN upper left, count down left edge in top view, then across base. Axes per pp. 13, 29. Board R90.
- **package reference** — PS-ITG-3200A-00-01.4 p. 30, QFN-24. Different reserved pins compared with IMU-3000.
- **secondary reference** — InvenSense Rev 1.7 pp. 14&#x2013;15, 24&#x2013;26 and 29, https://www.farnell.com/datasheets/2645523.pdf (queue/601_1100/evidence/1075/farnell.pdf). Page 25 references MPU-30X0. Confirm the land pattern independently.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | InvenSense |
| OOMP ID | `electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_itg_3200` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 4 &#x00D7; 4 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C up to 400 kHz. AD0 selects 0x68 low or 0x69 high. No secondary bus. |
| Pin notes | Ground pin 11 and unused CLKIN. Leave 6, 7, 19, 21 and 22 open. Pins 2&#x2013;5 and 14&#x2013;17 have no internal connection. Grounded AD0 selects 0x68 on the SparkFun board. |
| Range | &#x00B1;2000 &#x00B0;/s at FS_SEL=3. 16-bit digital outputs, 14.375 LSB per &#x00B0;/s typical. |
| Supply | VDD 2.1&#x2013;3.6 V, VLOGIC 1.71 V to VDD. Never exceed VDD. |
| Supply current ma typ | 6.5 |





## Engineering drawings


[![InvenSense ITG-3200 three-axis digital gyroscope, QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Farnell 1858279 lists TDK InvenSense ITG-3200, 24-pin QFN. No longer manufactured. Confirm traceability and silicon revision before use.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 4 mm |
| Width | 4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ITG-3200` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CLKIN | input |
| 2 | NC | no_connect |
| 3 | NC | no_connect |
| 4 | NC | no_connect |
| 5 | NC | no_connect |
| 6 | RESV | no_connect |
| 7 | RESV | no_connect |
| 8 | VLOGIC | power_in |
| 9 | AD0 | input |
| 10 | REGOUT | passive |
| 11 | RESV-G | passive |
| 12 | INT | output |
| 13 | VDD | power_in |
| 14 | NC | no_connect |
| 15 | NC | no_connect |
| 16 | NC | no_connect |
| 17 | NC | no_connect |
| 18 | GND | power_in |
| 19 | RESV | no_connect |
| 20 | CPOUT | passive |
| 21 | RESV | no_connect |
| 22 | RESV | no_connect |
| 23 | SCL | input |
| 24 | SDA | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://de.farnell.com/en-DE/invensense/itg-3200/ic-gyro-tri-axis-2000-deg-s-24qfn/dp/1858279)



InvenSense PS-ITG-3200A-00-01.4 Rev 1.4 via Seeed Studio. Preliminary specification per p. 5. Electrical pp. 7&#x2013;8, pinout and capacitors pp. 13&#x2013;14, axes p. 29, package and marking pp. 30&#x2013;31, dry die pad p. 34.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_itg_3200)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `gyroscope_3_axis` |
| 5 | `qfn_24` |
| 14 | `invensense` |
| 15 | `itg_3200` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_itg_3200.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_itg_3200.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_itg_3200)



[Browse this category](../../navigation/electronic/ic/sensor/gyroscope_3_axis/qfn_24/invensense/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).