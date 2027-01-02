# InvenSense IMU-3000 three-axis gyroscope with motion processor QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gyroscope_3_axis/qfn_24/invensense/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`82YFBC`** or the three words **song bike silk**.






## Drawing and model handoff

- **assembly** — Do not solder exposed die pad. Verify keepout, symmetric routing, charge pump and regulator capacitors and clock selection. Ground RESV-G pin 11, leave 19 and 21 open. Check VLOGIC never exceeds VDD.
- **board evidence** — SparkFun IMU Fusion Board U1 QFN-24. Pins 6/7 auxiliary N$1/N$3, 8/13 VCC, 9/11/18 GND, 10 N$4, 12 IMU_INT, 20 N$2, 23/24 SCL/SDA. CLKIN and CLKOUT open. All lands 0.80 &#x00D7; 0.30 centred at &#x00B1;2.00, pitch 0.50. Top GND polygon present. Review final pour clearance.
- **dimensions** — 4.00 square &#x00B1;0.10, height 0.90 &#x00B1;0.05. Bottom view p. 44 D2 3.00 and E2 2.80. Terminal width 0.25, length 0.40 top and bottom or 0.35 left and right, pitch 0.50 mm.
- **land pattern** — KiCad InvenSense master with 24 peripheral lands 0.85 &#x00D7; 0.30 at &#x00B1;1.95. Page 45 suggests 0.35 wide, lengths 0.80 and 0.75. No central PCB pad. Keep top copper and paste out from under the exposed die pad per p. 46.
- **marking** — Top view p. 51 section 11.11. InvenSense over IMU-3000 below the upper-left pin mark. Exclude traceability, foundry, vendor, year, week and revision fields.
- **model reference** — Follow mechanical table p. 44 for the asymmetric dry die pad. The p. 45 PCB table lists X and Y in the opposite order. Lead corner relief and lettering placement illustrative.
- **orientation** — Top view pin 1 CLKIN at upper left. Axes per p. 14. Board rotates U1 by 90&#x00B0;.
- **package reference** — IMU-3000 QFN-24 per p. 14. Three-axis gyro with external accelerometer interface. No integrated accelerometer. Obsolete listing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | InvenSense |
| OOMP ID | `electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 4 &#x00D7; 4 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C with secondary bus for external accelerometer |
| Range | Selectable &#x00B1;250, &#x00B1;500, &#x00B1;1000 or &#x00B1;2000 &#x00B0;/s |
| Supply | VDD 2.1&#x2013;3.6 V, VLOGIC 1.71 V to VDD |
| Temperature | &#x2212;40 to +85 &#x00B0;C specified |





## Engineering drawings


[![InvenSense IMU-3000 three-axis gyroscope with motion processor QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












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
| Manufacturer part number | `IMU-3000` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CLKIN | input |
| 2 | NC | no_connect |
| 3 | NC | no_connect |
| 4 | NC | no_connect |
| 5 | NC | no_connect |
| 6 | AUX_DA | bidirectional |
| 7 | AUX_CL | output |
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
| 22 | CLKOUT | output |
| 23 | SCL | input |
| 24 | SDA | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/tdk-invensense/IMU-3000/5413833)



InvenSense PS-IMU-3000A-00-01.1 Rev. 1.1, pp. 7&#x2013;9, 14&#x2013;15, 44&#x2013;46, 51. Manufacturer specification archived by Strawberry Linux. DigiKey 5413833 lists obsolete.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000)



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
| 15 | `imu_3000` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000)



[Browse this category](../../navigation/electronic/ic/sensor/gyroscope_3_axis/qfn_24/invensense/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).