# u-blox NINA-W102-01B Wi-Fi and Bluetooth Open CPU module with integral PIFA

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/bluetooth/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2AMAXO`** or the three words **depart mercy kick**.






## Drawing and model handoff

- **assembly** — Confirm module revision, ESP firmware, UART direction, boot straps, board edge clearance, keepouts and stencil. Leave 11,15,33 open. 13 open or grounded only.
- **board evidence** — Airlift Bitsy U5 and PyPortal Pynt U3. 3.3 V on 9 and 10, 11/13/15/33 open, all 12 centre grounds connected. SPI MISO 1 and MOSI 31 require AirLift firmware routing. UART and LED nets vary. Source model alone omits revision.
- **dimensions** — Fig. 7. 14 x 10 x 3.8 nominal. Allow +0.4 height tolerance and up to 0.6 PIFA overhang.
- **land pattern** — Top view from Figs. 2 and 7. Copper matches module contacts. All 36 numbered lands match both boards. Ground array shifted 0.02 mm from Eagle to use dimension L. Check stencil and impose antenna keepout on all layers manually.
- **marking** — Table 24 model name NINA-W102 on 7.5 square label with red dot at pin 1. Approximate placement. Omit serial matrix, version, date and logo.
- **model reference** — Fig. 7. Nominal contact map and folded PIFA envelope. Shield radius, label thickness, antenna slots and bends illustrative.
- **orientation** — PCB antenna down and pin 1 upper left. Display rotated counterclockwise, PIFA right and pin 1 lower left.
- **package reference** — 36 numbered LGA terminals plus 12 ground lands G1-G12 numbered locally. Module pads named by ESP32 GPIO to match Eagle.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_wifi_bluetooth_u_blox_nina_w102_01b` |
| Type | Module |
| Package / style | wifi |
| Outline | 14.0 &#x00D7; 10.0 mm |
| Documented pins | 48 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Lifecycle | NRND |
| Platform | ESP32-D0WDQ6-V3, 16 Mbit flash |
| Protocol | 2.4 GHz Wi-Fi and Bluetooth |
| Supply | VCC and VCC_IO 3.0 to 3.6 V at -20 to +85 C or 3.0 to 3.45 V at -40 to +85 C |





## Engineering drawings


[![u-blox NINA-W102-01B Wi-Fi and Bluetooth Open CPU module with integral PIFA A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ground Pitch | 1.15 mm |
| Height | 3.8 mm |
| Inner Pitch | 1.1 mm |
| Length | 14.0 mm |
| Pitch | 1.0 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NINA-W102-01B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IO23 | bidirectional |
| 2 | GPI34 | input |
| 3 | GPI39 | input |
| 4 | GPI36 | input |
| 5 | IO32 | bidirectional |
| 6 | GND | power_in |
| 7 | IO33/LPO_IN | bidirectional |
| 8 | IO21 | bidirectional |
| 9 | VCC_IO | power_in |
| 10 | VCC | power_in |
| 11 | RSVD | no_connect |
| 12 | GND | power_in |
| 13 | NC_OR_GND | passive |
| 14 | GND | power_in |
| 15 | RSVD | no_connect |
| 16 | IO25 | bidirectional |
| 17 | IO26 | bidirectional |
| 18 | IO27 | bidirectional |
| 19 | RESET_N | input |
| 20 | IO22 | bidirectional |
| 21 | IO19 | bidirectional |
| 22 | IO1/TX | bidirectional |
| 23 | IO3/RX | bidirectional |
| 24 | IO4 | bidirectional |
| 25 | IO2 | bidirectional |
| 26 | GND | power_in |
| 27 | IO0/SYS_BOOT | bidirectional |
| 28 | IO5 | bidirectional |
| 29 | IO18 | bidirectional |
| 30 | GND | power_in |
| 31 | IO14 | bidirectional |
| 32 | IO15 | bidirectional |
| 33 | RSVD | no_connect |
| 34 | GPI35 | input |
| 35 | IO13 | bidirectional |
| 36 | IO12 | bidirectional |
| G1 | GND | power_in |
| G10 | GND | power_in |
| G11 | GND | power_in |
| G12 | GND | power_in |
| G2 | GND | power_in |
| G3 | GND | power_in |
| G4 | GND | power_in |
| G5 | GND | power_in |
| G6 | GND | power_in |
| G7 | GND | power_in |
| G8 | GND | power_in |
| G9 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.u-blox.com/en/product/nina-w10-series-open-cpu)



u-blox UBX-17065507 R17 pp. 2, 15-19, 21, 28, 48-49. Professional grade NINA-W102-01B. Type -01B-00. Do not substitute W101 or W106.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_bluetooth_u_blox_nina_w102_01b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 4 | `bluetooth` |
| 14 | `u_blox` |
| 15 | `nina_w102_01b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_bluetooth_u_blox_nina_w102_01b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_bluetooth_u_blox_nina_w102_01b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_bluetooth_u_blox_nina_w102_01b)



[Browse this category](../../navigation/electronic/module/wifi/bluetooth/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).