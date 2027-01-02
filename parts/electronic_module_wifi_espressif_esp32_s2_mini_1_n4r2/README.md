# Espressif ESP32-S2-MINI-1-N4R2 Wi-Fi module, 4 MB flash and 2 MB PSRAM

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9TVOAH`** or the three words **winner inquiry maximum**.






## Drawing and model handoff

- **assembly** — NRND. Check actual order, boot GPIO0/45/46, EN timing, thermal vias, antenna edge and keepout through every layer. Do not route 26 or 27.
- **board evidence** — All three U1 placements agree to 0.00001 mm after translation. Source lands inch-rounded. Grounds and USB correct, 26/27 open. 4+2 MB supported by https://www.adafruit.com/product/5000 and https://learn.adafruit.com/esp32-s2-reverse-tft-feather/overview and https://learn.adafruit.com/adafruit-esp32-s2-tft-feather/overview . Exact populated revision unspecified.
- **dimensions** — Fig. 8, 15.4 x 20.0 &#x00B1;0.2, height 2.4 &#x00B1;0.15. Cover 14.0 x 13.55. Antenna at top.
- **land pattern** — Checked Fig. 10 and all 73 KiCad centres. 60 lands 0.4 x 0.8 at 0.85 pitch, 4 square corners 0.8, nine 1.2 ground pads at 1.65 pitch, all numbered 61. Source 66&#x2013;73 mapped to 61.
- **marking** — ESP32-S2-MINI-1 per https://cdn-shop.adafruit.com/970x728/5000-17.jpg . Omit logo, certifications, matrix, lot and order suffix.
- **model reference** — Fig. 8 body, shield, underside and PCB antenna. Trace widths, metal finish and lettering placement approximate. No STEP file installed.
- **orientation** — Pin 1 left, 3V3 on 3. The lower left dot on the shield differs from pin 1. Ground 61 upper left bevel on PCB.
- **package reference** — PCB antenna, 65 numbers, 73 contacts. N4R2 reserves IO26 for PSRAM. Exclude 1U and original ESP32-MINI-1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2` |
| Type | Module |
| Package / style | wifi |
| Outline | 15.4 &#x00D7; 20.0 mm |
| Documented pins | 65 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Chip | ESP32-S2FN4R2, integrated 4 MB flash and 2 MB PSRAM |
| Radio | 2.4 GHz 802.11 b/g/n PCB antenna |
| Supply | 3.0&#x2013;3.6 V, supply capacity at least 500 mA |
| Temperature | -40 to +85 C |
| Usb | GPIO19 D- and GPIO20 D+ |





## Engineering drawings


[![Espressif ESP32-S2-MINI-1-N4R2 Wi-Fi module, 4 MB flash and 2 MB PSRAM A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.4 mm |
| Length | 15.4 mm |
| Pcb Thickness | 0.8 mm |
| Pitch | 0.85 mm |
| Width | 20.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-S2-MINI-1-N4R2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | power_in |
| 3 | 3V3 | power_in |
| 4 | IO0 | bidirectional |
| 5 | IO1 | bidirectional |
| 6 | IO2 | bidirectional |
| 7 | IO3 | bidirectional |
| 8 | IO4 | bidirectional |
| 9 | IO5 | bidirectional |
| 10 | IO6 | bidirectional |
| 11 | IO7 | bidirectional |
| 12 | IO8 | bidirectional |
| 13 | IO9 | bidirectional |
| 14 | IO10 | bidirectional |
| 15 | IO11 | bidirectional |
| 16 | IO12 | bidirectional |
| 17 | IO13 | bidirectional |
| 18 | IO14 | bidirectional |
| 19 | IO15 | bidirectional |
| 20 | IO16 | bidirectional |
| 21 | IO17 | bidirectional |
| 22 | IO18 | bidirectional |
| 23 | IO19 | bidirectional |
| 24 | IO20 | bidirectional |
| 25 | IO21 | bidirectional |
| 26 | IO26_PSRAM | no_connect |
| 27 | NC | no_connect |
| 28 | IO33 | bidirectional |
| 29 | IO34 | bidirectional |
| 30 | GND | power_in |
| 31 | IO35 | bidirectional |
| 32 | IO36 | bidirectional |
| 33 | IO37 | bidirectional |
| 34 | IO38 | bidirectional |
| 35 | IO39 | bidirectional |
| 36 | IO40 | bidirectional |
| 37 | IO41 | bidirectional |
| 38 | IO42 | bidirectional |
| 39 | TXD0 | bidirectional |
| 40 | RXD0 | bidirectional |
| 41 | IO45 | bidirectional |
| 42 | GND | power_in |
| 43 | GND | power_in |
| 44 | IO46 | input |
| 45 | EN | input |
| 46 | GND | power_in |
| 47 | GND | power_in |
| 48 | GND | power_in |
| 49 | GND | power_in |
| 50 | GND | power_in |
| 51 | GND | power_in |
| 52 | GND | power_in |
| 53 | GND | power_in |
| 54 | GND | power_in |
| 55 | GND | power_in |
| 56 | GND | power_in |
| 57 | GND | power_in |
| 58 | GND | power_in |
| 59 | GND | power_in |
| 60 | GND | power_in |
| 61 | GND | power_in |
| 62 | GND | power_in |
| 63 | GND | power_in |
| 64 | GND | power_in |
| 65 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://documentation.espressif.com/esp32-s2-mini-1_esp32-s2-mini-1u_datasheet_en.html)



Espressif ESP32-S2-MINI-1 & MINI-1U v1.6 pp. 3, 10&#x2013;12, 15, 24&#x2013;25. S2 Wi-Fi only. Disregard S3 link and Bluetooth description in KiCad footprint.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `espressif` |
| 15 | `esp32_s2_mini_1_n4r2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).