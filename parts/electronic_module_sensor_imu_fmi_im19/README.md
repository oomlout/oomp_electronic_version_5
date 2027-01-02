# Feyman IM19 inertial module for GNSS tilt compensation

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/sensor/imu/fmi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`TWQWEI`** or the three words **best flame company**.






## Drawing and model handoff

- **assembly** — HOLD for assembly until module revision, UART3 and mechanical keepout confirmed. Mount without stress away from convection, check GNSS PPS alignment.
- **board evidence** — SparkFun IM19 U2. VCC 6/10 3.3 V. NC labels on 13/14 conflict with routed RXD3/TXD3. Follow manufacturer UART3. Debug 19/20 reserved.
- **dimensions** — 14.8 &#x00D7; 18.4 &#x00D7; 3.2 &#x00B1;0.1 mm height. GND 21 at X +0.52 Y &#x2212;1.52 from centre.
- **land pattern** — 1.60 &#x00D7; 0.80 lands and 3 &#x00D7; 3 GND. Approximate p. 5 lower-right keepout between centreline X +0.52 and right pad edge X +6.60, Y +1.85 to +9.20. Check stencil on centre pad.
- **marking** — GPS-29469 product.jpg shows FMI and IM19 running downwards when pin one is upper left. Secondary PN appears revision II. Omit revision, lot, serial and matrix.
- **model reference** — Parametric p. 5 with approximate metal cover, label, castellations and base per product photo. Offset reference.png shows bare lands. Other side carries LG290P.
- **orientation** — Top left BOOT, +X toward top and +Y right. Axis origin 4.68 mm from left, 3.48 mm from bottom.
- **package reference** — FMI guide section 2.4, 20 perimeter pads and exposed GND 21.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Feyman (FMI) |
| OOMP ID | `electronic_module_sensor_imu_fmi_im19` |
| Type | Module |
| Package / style | sensor |
| Outline | 14.8 &#x00D7; 18.4 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Acceleration | &#x00B1;8 g |
| Gyroscope | &#x00B1;1000 &#x00B0;/s |
| Ports | 3.3 V UART, GNSS on UART2 and 1PPS |
| Reset | Low for 10 ms |
| Supply | 3.0&#x2013;3.6 V, 130 mA typical, 140 mA max |





## Engineering drawings


[![Feyman IM19 inertial module for GNSS tilt compensation A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Centre Pad | 3.0 mm |
| Height | 3.2 mm |
| Length | 14.8 mm |
| Pitch | 1.27 mm |
| Width | 18.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IM19` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BOOT | input |
| 2 | ~{RESET} | input |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | GPIO | output |
| 6 | 3V3 | power_in |
| 7 | UART2_TX | output |
| 8 | UART2_RX | input |
| 9 | GND | power_in |
| 10 | 3V3 | power_in |
| 11 | NC | no_connect |
| 12 | NC | no_connect |
| 13 | UART3_RX | input |
| 14 | UART3_TX | output |
| 15 | 1PPS | input |
| 16 | UART1_TX | output |
| 17 | UART1_RX | input |
| 18 | GND | power_in |
| 19 | SWDIO | bidirectional |
| 20 | SWCLK | input |
| 21 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkpnt-gnss-flex-module-lg290p-im19-imu.html)



FMI IM19 Product Integration Guide v1.4.1 pp. 3&#x2013;5, linked by SparkFun U2 IC-26590. GPS-29469 provides a photo of the IM19 family only, not the module order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_sensor_imu_fmi_im19)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `sensor` |
| 4 | `imu` |
| 14 | `fmi` |
| 15 | `im19` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_sensor_imu_fmi_im19.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_sensor_imu_fmi_im19.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_sensor_imu_fmi_im19)



[Browse this category](../../navigation/electronic/module/sensor/imu/fmi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).