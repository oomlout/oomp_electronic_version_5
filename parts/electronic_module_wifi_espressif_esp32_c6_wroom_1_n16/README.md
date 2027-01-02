# Espressif ESP32-C6-WROOM-1-N16 Wi-Fi 6, Bluetooth LE and 802.15.4 module, 16 MB

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4ZWRQH`** or the three words **length pioneer matrix**.






## Drawing and model handoff

- **assembly** — Check 0.5 mm row shift per side before placement. Keep antenna clear on every layer and verify board-edge position. Review EP vias and paste, EN bias and strap loads on GPIO4,5,8,9,15. Confirm supplied flash size separately.
- **board evidence** — SparkFun Thing Plus ESP32-C6 U1 IC-19032 NARROW uses &#x00B1;8.25 rows. Pads 29&#x2013;37 all ground match EP 29. 6/7 SDA/SCL, 13/14 USB &#x2212;/+, 15 BOOT, 16&#x2013;19 CS/SCK/PICO/POCI, 22 open, 24/25 UART RX/TX.
- **dimensions** — 18 &#x00D7; 25.5. Use Fig. 8 height 3.10 &#x00B1;0.15 confirmed by v1.2 over preliminary Table 1 value 3.2. Allow preliminary &#x00B1;0.25 plan dimensions. Shield 15.8 &#x00D7; 17.6.
- **land pattern** — Fig. 10 of v0.6 matches Fig. 11 of v1.2. Rows &#x00B1;8.75 with 1.50 &#x00D7; 0.90 lands. EP 3 &#x00D7; 3 of 0.8 square at 1.25 pitch centred (&#x2212;1.505, +0.46). Outer copper keepout 18 &#x00D7; 6 under antenna. Thermal vias left to board designer.
- **marking** — DEV-22924 photograph shows ESP32-C6-WROOM-1 upright on shield. No N16 added. Omit brand, compliance, trace and QR fields.
- **model reference** — Fig. 8 and assembled photo. Copper routing, lid finish, castellations and typography illustrative. No RF design inferred.
- **orientation** — Antenna up. 1 GND starts upper left. 14 USB D+ at lower left, 15 IO9 opposite, 28 GND upper right. 22 NC. Nine ground lands share 29.
- **package reference** — SparkFun-specific N16 candidate. Confirm sourcing before purchase. Exclude 1U external antenna, MINI and standard N4/N8 variants.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_wifi_espressif_esp32_c6_wroom_1_n16` |
| Type | Module |
| Package / style | wifi |
| Outline | 18.0 &#x00D7; 25.5 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Integrated PCB antenna |
| Flash | 16 MB quad SPI per SparkFun and preliminary v0.6 Table 1 |
| Radio | 2.4 GHz Wi-Fi 6, Bluetooth LE, Zigbee and Thread |
| Supply voltage | 3.0&#x2013;3.6 V, nominal 3.3 V, supply capable of at least 500 mA |
| Temperature | &#x2212;40 to +85 &#x00B0;C per v0.6 |





## Engineering drawings


[![Espressif ESP32-C6-WROOM-1-N16 Wi-Fi 6, Bluetooth LE and 802.15.4 module, 16 MB A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Depth | 6.0 mm |
| Height | 3.1 mm |
| Lead Pitch | 1.27 mm |
| Length | 18.0 mm |
| Maximum Height | 3.25 mm |
| Pcb Thickness | 0.8 mm |
| Width | 25.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-C6-WROOM-1-N16` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | 3V3 | power_in |
| 3 | EN | input |
| 4 | IO4 | bidirectional |
| 5 | IO5 | bidirectional |
| 6 | IO6 | bidirectional |
| 7 | IO7 | bidirectional |
| 8 | IO0 | bidirectional |
| 9 | IO1 | bidirectional |
| 10 | IO8 | bidirectional |
| 11 | IO10 | bidirectional |
| 12 | IO11 | bidirectional |
| 13 | IO12/USB_D- | bidirectional |
| 14 | IO13/USB_D+ | bidirectional |
| 15 | IO9 | bidirectional |
| 16 | IO18 | bidirectional |
| 17 | IO19 | bidirectional |
| 18 | IO20 | bidirectional |
| 19 | IO21 | bidirectional |
| 20 | IO22 | bidirectional |
| 21 | IO23 | bidirectional |
| 22 | NC | no_connect |
| 23 | IO15 | bidirectional |
| 24 | RXD0/IO17 | bidirectional |
| 25 | TXD0/IO16 | bidirectional |
| 26 | IO3 | bidirectional |
| 27 | IO2 | bidirectional |
| 28 | GND | power_in |
| 29 | EPAD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-thing-plus-esp32-c6.html)



Espressif pre-release v0.6 pp. 4, 10&#x2013;12, 15, 29&#x2013;30 via SparkFun DEV-22924. SparkFun listing and hookup guide explicitly specify N16. Espressif v1.2 pp. 4, 39, 41, 46 saved as comparison.pdf under evidence/854. N16 removed from standard table in v1.0.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_c6_wroom_1_n16)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `espressif` |
| 15 | `esp32_c6_wroom_1_n16` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_c6_wroom_1_n16.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_c6_wroom_1_n16.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_c6_wroom_1_n16)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).