# Espressif ESP32-S3-DevKitC-1-N8 development board with ESP32-S3-WROOM-1-N8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/development_board/esp32_s3/devkitc/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9L73MN`** or the three words **volume account name**.






## Drawing and model handoff

- **assembly** — Hold &#x00D8;0.8 carrier drills too tight for 0.64 square. Check exclusive population and supply isolation, USB contention, straps, revision LED GPIO38 on v1.1 vs 48 on V1.0.
- **board evidence** — Rank 989 Easyduino U2 native KiCad. All 44 functions match. EN on 3, VBUS on 21, USB2 on 25/26. GPIO35&#x2013;37 routed, avoid octal memory builds. WROOM and development board options on same schematic, exact population unknown.
- **dimensions** — 25.4 &#x00D7; 62.74 PCB, 22 pins per side at 2.54, lower pair 8 from edge. Estimate antenna overhang 6.68, USB lip 0.8 and 13.45 overall height including header.
- **land pattern** — Use &#x00D8;1.05 plated holes on 22.86 centres for assumed 0.64 square posts. Body envelope includes projections. Provide manual all-layer antenna keepout and cable clearance.
- **marking** — Official v1.1 photo shows ESPRESSIF and ESP32-S3-WROOM-1 upright with antenna left. Exclude matrix, approvals and production text. LCSC image placeholder.
- **model reference** — V1 drawing and v1.1 photo. Estimate headers, sockets, passives, chip placement, shield height. Display only.
- **orientation** — Antenna up, pin 1 top left 3V3. Left 1&#x2013;22 downward and right 44&#x2013;23 downward per Easyduino. Display rotated CCW.
- **package reference** — ESP32-S3-DevKitC-1-N8 dual micro USB. Assume v1.1. V1 outline from manufacturer guide.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8` |
| Type | Module |
| Package / style | development board |
| Outline | 70.22 &#x00D7; 25.4 mm |
| Documented pins | 44 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interfaces | 2.4 GHz Wi-Fi and BLE, native USB on IO19/20 and USB-UART on IO43/44 |
| Logic | 3.3 V GPIO |
| Module | ESP32-S3-WROOM-1-N8, 8 MB quad flash, no PSRAM, PCB antenna |
| Supply | USB or 5V pin or 3V3 pin, one supply method at a time |





## Engineering drawings


[![Espressif ESP32-S3-DevKitC-1-N8 development board with ESP32-S3-WROOM-1-N8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Estimated Length Overall | 70.22 mm |
| Header Pitch | 2.54 mm |
| Height | 13.45 mm |
| Lead Span | 53.34 mm |
| Length | 70.22 mm |
| Pcb Length | 62.74 mm |
| Row Spacing | 22.86 mm |
| Width | 25.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-S3-DevKitC-1-N8` |
| JLCPCB | [`C20438410`](https://jlcpcb.com/partdetail/C20438410) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 3V3 | passive |
| 2 | 3V3 | passive |
| 3 | EN | input |
| 4 | IO4/ADC1_CH3 | bidirectional |
| 5 | IO5/ADC1_CH4 | bidirectional |
| 6 | IO6/ADC1_CH5 | bidirectional |
| 7 | IO7/ADC1_CH6 | bidirectional |
| 8 | IO15/ADC2_CH4/XTAL32K_P | bidirectional |
| 9 | IO16/ADC2_CH5/XTAL32K_N | bidirectional |
| 10 | IO17/ADC2_CH6 | bidirectional |
| 11 | IO18/ADC2_CH7 | bidirectional |
| 12 | IO8/ADC1_CH7 | bidirectional |
| 13 | IO3/ADC1_CH2 | bidirectional |
| 14 | IO46 | bidirectional |
| 15 | IO9/ADC1_CH8 | bidirectional |
| 16 | IO10/ADC1_CH9 | bidirectional |
| 17 | IO11/ADC2_CH0 | bidirectional |
| 18 | IO12/ADC2_CH1 | bidirectional |
| 19 | IO13/ADC2_CH2 | bidirectional |
| 20 | IO14/ADC2_CH3 | bidirectional |
| 21 | 5V | passive |
| 22 | GND | power_in |
| 23 | GND | power_in |
| 24 | GND | power_in |
| 25 | IO19/USB_D- | bidirectional |
| 26 | IO20/USB_D+ | bidirectional |
| 27 | IO21 | bidirectional |
| 28 | IO47 | bidirectional |
| 29 | IO48 | bidirectional |
| 30 | IO45 | bidirectional |
| 31 | IO0 | bidirectional |
| 32 | IO35 | bidirectional |
| 33 | IO36 | bidirectional |
| 34 | IO37 | bidirectional |
| 35 | IO38 | bidirectional |
| 36 | IO39/MTCK | bidirectional |
| 37 | IO40/MTDO | bidirectional |
| 38 | IO41/MTDI | bidirectional |
| 39 | IO42/MTMS | bidirectional |
| 40 | IO2/ADC1_CH1 | bidirectional |
| 41 | IO1/ADC1_CH0 | bidirectional |
| 42 | IO44/U0RXD | bidirectional |
| 43 | IO43/U0TXD | bidirectional |
| 44 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Espressif DevKitC-1 dimensions V1 2021-03-12 p.1 linked by https://docs.espressif.com/projects/esp-idf/en/v5.0.6/esp32s3/hw-reference/esp32s3/user-guide-devkitc-1.html with v1.1 pin list, N8 memory table and photo. Separate v1.1 schematic timed out, use saved pinout.jpg. C20438410 order, check revision.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `development_board` |
| 4 | `esp32_s3` |
| 5 | `devkitc` |
| 14 | `espressif` |
| 15 | `esp32_s3_devkitc_1_n8` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8)



[Browse this category](../../navigation/electronic/module/development_board/esp32_s3/devkitc/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).