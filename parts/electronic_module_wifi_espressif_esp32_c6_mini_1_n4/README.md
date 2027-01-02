# Espressif ESP32-C6-MINI-1-N4 Wi-Fi 6, BLE and 802.15.4 module, 4 MB flash

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9S007C`** or the three words **whisper scan twelve**.






## Drawing and model handoff

- **assembly** — Check fitted temperature grade, strapping pins, EN timing, GND lands, thermal vias, board edge and all-layer antenna keepout. Leave NC open.
- **board evidence** — Feather 4 MB per https://learn.adafruit.com/adafruit-esp32-c6-feather/overview . Neither board specifies N4 vs H4. Fruit Jam capacity unverified. Both use GND 49 and 54&#x2013;61 at 1.95 pitch, 61 copper-only 0.5 square. Check stencil and vias before use. NC open.
- **dimensions** — Fig. 10-1, 13.2 x 16.6 &#x00B1;0.2, height 2.4 &#x00B1;0.15. Cover 11.95 x 9.95.
- **land pattern** — Fig. 11-1. 48 lands 0.4 x 0.8 at 0.8 pitch, four 0.7 square corners. Nine 1.45 square GND lands at 1.975 pitch on 49 in KiCad.
- **marking** — ESP32-C6-MINI-1 per https://cdn-shop.adafruit.com/970x728/5933-11.jpg . Omit logos, certifications, matrix, lot and order suffix.
- **model reference** — Fig. 10-1 body, shield, underside and PCB antenna. Trace widths, metal finish and lettering placement approximate. No local STEP.
- **orientation** — Antenna up, pin 1 left, 3V3 on 3. Lower left shield dot is separate from pin 1.
- **package reference** — PCB antenna, 53 pin numbers and 61 contacts. Exclude 1U and PICO.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_wifi_espressif_esp32_c6_mini_1_n4` |
| Type | Module |
| Package / style | wifi |
| Outline | 13.2 &#x00D7; 16.6 mm |
| Documented pins | 53 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Flash | 4 MB Quad SPI |
| Radio | 2.4 GHz Wi-Fi 6, BLE and 802.15.4, PCB antenna |
| Supply | 3.0&#x2013;3.6 V |
| Temperature | -40 to +85 C |
| Usb | GPIO12 D- and GPIO13 D+ |





## Engineering drawings


[![Espressif ESP32-C6-MINI-1-N4 Wi-Fi 6, BLE and 802.15.4 module, 4 MB flash A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.4 mm |
| Length | 13.2 mm |
| Pcb Thickness | 0.8 mm |
| Pitch | 0.8 mm |
| Width | 16.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-C6-MINI-1-N4` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | power_in |
| 3 | 3V3 | power_in |
| 4 | NC | no_connect |
| 5 | IO2 | bidirectional |
| 6 | IO3 | bidirectional |
| 7 | NC | no_connect |
| 8 | EN | input |
| 9 | IO4 | bidirectional |
| 10 | IO5 | bidirectional |
| 11 | GND | power_in |
| 12 | IO0 | bidirectional |
| 13 | IO1 | bidirectional |
| 14 | GND | power_in |
| 15 | IO6 | bidirectional |
| 16 | IO7 | bidirectional |
| 17 | IO12 | bidirectional |
| 18 | IO13 | bidirectional |
| 19 | IO14 | bidirectional |
| 20 | IO15 | bidirectional |
| 21 | NC | no_connect |
| 22 | IO8 | bidirectional |
| 23 | IO9 | bidirectional |
| 24 | IO18 | bidirectional |
| 25 | IO19 | bidirectional |
| 26 | IO20 | bidirectional |
| 27 | IO21 | bidirectional |
| 28 | IO22 | bidirectional |
| 29 | IO23 | bidirectional |
| 30 | RXD0 | bidirectional |
| 31 | TXD0 | bidirectional |
| 32 | NC | no_connect |
| 33 | NC | no_connect |
| 34 | NC | no_connect |
| 35 | NC | no_connect |
| 36 | GND | power_in |
| 37 | GND | power_in |
| 38 | GND | power_in |
| 39 | GND | power_in |
| 40 | GND | power_in |
| 41 | GND | power_in |
| 42 | GND | power_in |
| 43 | GND | power_in |
| 44 | GND | power_in |
| 45 | GND | power_in |
| 46 | GND | power_in |
| 47 | GND | power_in |
| 48 | GND | power_in |
| 49 | GND | power_in |
| 50 | GND | power_in |
| 51 | GND | power_in |
| 52 | GND | power_in |
| 53 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://documentation.espressif.com/esp32-c6-mini-1_mini-1u_datasheet_en.html)



Espressif ESP32-C6-MINI-1 & MINI-1U v1.5 pp. 4, 10&#x2013;11, 41, 44. N4 PCB antenna.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_c6_mini_1_n4)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `espressif` |
| 15 | `esp32_c6_mini_1_n4` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_c6_mini_1_n4.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_c6_mini_1_n4.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_c6_mini_1_n4)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).