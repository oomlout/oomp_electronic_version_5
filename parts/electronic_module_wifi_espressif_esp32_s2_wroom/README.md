# Espressif ESP32-S2-WROOM 4 MB Wi-Fi module with PCB antenna (EOL)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`32ZMNT`** or the three words **excuse bus urban**.






## Drawing and model handoff

- **assembly** — EOL. Verify sourcing, EN timing, straps GPIO0/45/46, thermal vias and paste. Place antenna over board edge or set all-layer antenna clearance per Espressif design guidance. Footprint only excludes front copper.
- **board evidence** — U1 on SparkFun 17743 matches GPIO and USB, strapping, power and UART. GNDEP0&#x2013;8 map to ground 43. Rotated original uses 16.49 row spacing, 1.1 ground squares and displaced array. Source library description incorrectly says ESP-WROOM-32D. Redesign only.
- **dimensions** — Fig. 8, 18 x 31 &#x00B1;0.2 mm, height 3.3 &#x00B1;0.15. PCB 0.8. Cover 15.84 x 22.9.
- **land pattern** — Fig. 10, 42 lands 0.9 x 1.5 at 1.5 pitch. Rows 17.5 apart. Nine 1 mm ground squares at 1.5 pitch. Top copper exclusion across 6.22 mm antenna section. WROVER footprint uses solid exposed pad and different alignment.
- **marking** — ESP32-S2-WROOM per https://cdn.sparkfun.com//assets/parts/1/6/8/6/2/17743-SparkFun_Thing_Plus_-_ESP32-S2_WROOM-01.jpg . Omit lot, logo, approval marks and matrix.
- **model reference** — Fig. 8 stepped lid, antenna, plated castellations and ground array. Trace profile, RF passives, finish and lettering placement approximate. No installed S2 WROOM STEP.
- **orientation** — Antenna up, pin 1 upper left below antenna, EN on 41. Exposed ground left of centre in top view.
- **package reference** — PCB antenna, 42 edge contacts. Number 43 assigned locally for nine exposed grounds. Exclude WROOM-I and WROVER.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_wifi_espressif_esp32_s2_wroom` |
| Type | Module |
| Package / style | wifi |
| Outline | 18.0 &#x00D7; 31.0 mm |
| Documented pins | 43 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Flash | 4 MB external SPI |
| Lifecycle | End of life |
| Radio | 2.4 GHz 802.11 b/g/n PCB antenna |
| Supply | 3.0&#x2013;3.6 V, supply capacity at least 500 mA |
| Temperature | -40 to +85 C |
| Usb | GPIO19 D- and GPIO20 D+ |





## Engineering drawings


[![Espressif ESP32-S2-WROOM 4 MB Wi-Fi module with PCB antenna (EOL) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Castellation Diameter | 0.55 mm |
| Height | 3.3 mm |
| Length | 18.0 mm |
| Pcb Thickness | 0.8 mm |
| Pitch | 1.5 mm |
| Width | 31.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-S2-WROOM` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | 3V3 | power_in |
| 3 | IO0 | bidirectional |
| 4 | IO1 | bidirectional |
| 5 | IO2 | bidirectional |
| 6 | IO3 | bidirectional |
| 7 | IO4 | bidirectional |
| 8 | IO5 | bidirectional |
| 9 | IO6 | bidirectional |
| 10 | IO7 | bidirectional |
| 11 | IO8 | bidirectional |
| 12 | IO9 | bidirectional |
| 13 | IO10 | bidirectional |
| 14 | IO11 | bidirectional |
| 15 | IO12 | bidirectional |
| 16 | IO13 | bidirectional |
| 17 | IO14 | bidirectional |
| 18 | IO15 | bidirectional |
| 19 | IO16 | bidirectional |
| 20 | IO17 | bidirectional |
| 21 | IO18 | bidirectional |
| 22 | IO19 | bidirectional |
| 23 | IO20 | bidirectional |
| 24 | IO21 | bidirectional |
| 25 | IO26 | bidirectional |
| 26 | GND | power_in |
| 27 | IO33 | bidirectional |
| 28 | IO34 | bidirectional |
| 29 | IO35 | bidirectional |
| 30 | IO36 | bidirectional |
| 31 | IO37 | bidirectional |
| 32 | IO38 | bidirectional |
| 33 | IO39 | bidirectional |
| 34 | IO40 | bidirectional |
| 35 | IO41 | bidirectional |
| 36 | IO42 | bidirectional |
| 37 | TXD0/IO43 | bidirectional |
| 38 | RXD0/IO44 | bidirectional |
| 39 | IO45 | bidirectional |
| 40 | IO46 | input |
| 41 | EN | input |
| 42 | GND | power_in |
| 43 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/products/17743)



Espressif ESP32-S2-WROOM & WROOM-I v1.5 pp. 3, 9&#x2013;11, 14, 23, 25. Table 1 EOL PCB antenna variant. Only 4 MB. SparkFun 17743 upstream document.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_s2_wroom)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `espressif` |
| 15 | `esp32_s2_wroom` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_s2_wroom.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_s2_wroom.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_s2_wroom)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).