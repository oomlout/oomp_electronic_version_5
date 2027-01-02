# ST LSM9DS0TR nine-axis accelerometer, gyroscope and magnetometer LGA-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/inertial_measurement_unit_9_axis/lga_24/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5VMWMN`** or the three words **note fiber method**.






## Drawing and model handoff

- **assembly** — Leave 1 open and ground 2&#x2013;6. Fit C1_XM and SETC_XM to SETP_XM capacitors per application circuit. Check both CS and SA0 straps and separate I/O supply.
- **board evidence** — Guide 62. Two TR references place pin 1 lower left, requiring 90&#x00B0; counterclockwise rotation. Two tray values use longer 0.29 &#x00D7; 0.70 lands at &#x00B1;1.875 and pin 1 upper left. Confirm BOM and overlap. One board separates 1.8 V I/O and 3.3 V supply. Check floating DEN_G and CS straps.
- **dimensions** — 4 &#x00D7; 4 &#x00D7; 1 mm nominal. 0.50 mm pitch, contacts 0.35 &#x00D7; 0.20 mm nominal, no exposed centre pad.
- **land pattern** — Derived from terminal centres and two TR board patterns, 0.40 &#x00D7; 0.21 mm at &#x00B1;1.725 mm. Confirm stencil and solder overlap before fabrication.
- **marking** — 9S0 first line observed on SparkFun boards. Omit the two variable lines. Compare https://cdn.sparkfun.com/assets/7/f/7/9/1/top-view-pinout.jpg and https://cdn.sparkfun.com/r/600-600/assets/parts/9/3/1/9/12636-01.jpg with dot upper left. No reel-specific legend established.
- **model reference** — Nominal body and 24 inset contacts per figure 21. Base split, ink, corner radii and index size illustrative.
- **orientation** — Index at top left. Pin 1 at left, pins 1&#x2013;6 downwards. Reflect the bottom view in figure 2 for the top-side footprint.
- **package reference** — Plastic LGA-24. TR is the reel order. LSM9DS0 is the tray order.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr` |
| Type | IC |
| Package / style | lga 24 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Acceleration | &#x00B1;2/4/6/8/16 g |
| Angular rate | &#x00B1;245/500/2000 &#x00B0;/s |
| Interface | I&#x00B2;C or SPI |
| Io supply | 1.71 V to VDD + 0.1 V |
| Magnetic field | &#x00B1;2/4/8/12 gauss |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Resolution | 16 bit |
| Supply voltage | 2.4 to 3.6 V |





## Engineering drawings


[![ST LSM9DS0TR nine-axis accelerometer, gyroscope and magnetometer LGA-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.0 mm |
| Maximum Height | 1.07 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LSM9DS0TR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RES_NC | no_connect |
| 2 | RES_GND | passive |
| 3 | RES_GND | passive |
| 4 | RES_GND | passive |
| 5 | GND | power_in |
| 6 | GND | power_in |
| 7 | C1_XM | passive |
| 8 | SETC_XM | passive |
| 9 | SETP_XM | passive |
| 10 | DEN_G | input |
| 11 | INT_G | output |
| 12 | DRDY_G | output |
| 13 | INT1_XM | output |
| 14 | INT2_XM | output |
| 15 | VDD | power_in |
| 16 | VDD | power_in |
| 17 | VDD | power_in |
| 18 | VDD_IO | power_in |
| 19 | CS_G | input |
| 20 | CS_XM | input |
| 21 | SCL/SPC | input |
| 22 | SDO_G/SA0_G | bidirectional |
| 23 | SDO_XM/SA0_XM | bidirectional |
| 24 | SDA | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/lsm9ds0-hookup-guide/all)



ST DocID024763 Rev 2 August 2013. TR tape and reel p. 1, pins pp. 11&#x2013;12, operating limits table 5, mechanical table 133 and figure 21 pp. 71&#x2013;72.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `inertial_measurement_unit_9_axis` |
| 5 | `lga_24` |
| 14 | `stmicroelectronics` |
| 15 | `lsm9ds0tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr)



[Browse this category](../../navigation/electronic/ic/sensor/inertial_measurement_unit_9_axis/lga_24/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).