# Espressif ESP32-WROVER-IE-N16R8 Wi-Fi and Bluetooth module with external antenna connector

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8XI1NZ`** or the three words **top art stand**.






## Drawing and model handoff

- **assembly** — Review source &#x00B1;9.00 vs recommended &#x00B1;8.75 rows, all-layer clearances, EP vias and paste and cable mating space. Verify EN, IO0/2/5/12/15 straps, especially IO12 pull-up vs flash voltage.
- **board evidence** — RTK EVK U1 IC-19265. Original SparkFun-RF ESP32-WROVER-E/IE device _IE-N16R8 resolves conversion warning. Rotate imported pad coordinates 90&#x00B0; CCW and shift Y &#x2212;0.46. GND and GNDT1&#x2013;8 map to 39. 14/23 SDA2/SCL2, 25 BOOT, 30/31/37 SPI, 34/35 CH340 TX/RX.
- **dimensions** — Fig. 11. 18 &#x00D7; 31.4 &#x00D7; 3.3 mm, each &#x00B1;0.15. Shield 15.84 &#x00D7; 24.09. Receptacle centre 2.25 from right and 23.05 from bottom.
- **land pattern** — Fig. 12 rows &#x00B1;8.75 mm, first Y &#x2212;8.26. 1.50 &#x00D7; 0.90 edge pads. Nine 0.90 squares on 1.40 pitch centred (&#x2212;1.50, &#x2212;0.46). Reserve 18 &#x00D7; 6.22 outer copper area at top.
- **marking** — C701352 photograph shows ESP32-WROVER-IE upright toward upper left on shield. Omit logo, QR, regulatory, memory and trace fields.
- **model reference** — Figs. 11, 13. Shield step and RF stack shown. Mask traces, finishes, edge plating and connector internals illustrative.
- **orientation** — Fig. 5 top, connector upper right. Pin 1 GND upper left. 17&#x2013;22, 27, 28 and 32 NC. Fig. 5 pin 39 GND covers nine thermal lands beyond the 38 edge contacts in Table 4.
- **package reference** — Table 2 IE-N16R8. External RF receptacle distinguishes IE from E.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_wifi_espressif_esp32_wrover_ie_n16r8` |
| Type | Module |
| Package / style | wifi |
| Outline | 18.0 &#x00D7; 31.4 mm |
| Documented pins | 39 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | External via U.FL, MHF I or AMC compatible receptacle |
| Flash | 16 MB quad SPI |
| Psram | 8 MB quad SPI |
| Radio | 2.4 GHz 802.11 b/g/n and Bluetooth BR/EDR and LE |
| Supply voltage | 3.0&#x2013;3.6 V, nominal 3.3 V, supply at least 500 mA |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Espressif ESP32-WROVER-IE-N16R8 Wi-Fi and Bluetooth module with external antenna connector A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Connector Offset From Bottom | 23.05 mm |
| Connector Offset From Right | 2.25 mm |
| Height | 3.3 mm |
| Lead Pitch | 1.27 mm |
| Length | 18.0 mm |
| Maximum Height | 3.45 mm |
| Pcb Thickness | 0.8 mm |
| Width | 31.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-WROVER-IE-N16R8` |
| JLCPCB | [`C701352`](https://jlcpcb.com/partdetail/C701352) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | 3V3 | power_in |
| 3 | EN | input |
| 4 | SENSOR_VP/IO36 | input |
| 5 | SENSOR_VN/IO39 | input |
| 6 | IO34 | input |
| 7 | IO35 | input |
| 8 | IO32 | bidirectional |
| 9 | IO33 | bidirectional |
| 10 | IO25 | bidirectional |
| 11 | IO26 | bidirectional |
| 12 | IO27 | bidirectional |
| 13 | IO14 | bidirectional |
| 14 | IO12 | bidirectional |
| 15 | GND | power_in |
| 16 | IO13 | bidirectional |
| 17 | NC | no_connect |
| 18 | NC | no_connect |
| 19 | NC | no_connect |
| 20 | NC | no_connect |
| 21 | NC | no_connect |
| 22 | NC | no_connect |
| 23 | IO15 | bidirectional |
| 24 | IO2 | bidirectional |
| 25 | IO0 | bidirectional |
| 26 | IO4 | bidirectional |
| 27 | NC | no_connect |
| 28 | NC | no_connect |
| 29 | IO5 | bidirectional |
| 30 | IO18 | bidirectional |
| 31 | IO19 | bidirectional |
| 32 | NC | no_connect |
| 33 | IO21 | bidirectional |
| 34 | RXD0/IO3 | bidirectional |
| 35 | TXD0/IO1 | bidirectional |
| 36 | IO22 | bidirectional |
| 37 | IO23 | bidirectional |
| 38 | GND | power_in |
| 39 | EPAD/GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Espressif ESP32-WROVER-E and ESP32-WROVER-IE v1.9 Chinese edition via LCSC C701352. PDF pp. 7, 11&#x2013;13, 17, 21, 23&#x2013;25. RTK EVK guide and EAGLE device confirm memory.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_wrover_ie_n16r8)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `espressif` |
| 15 | `esp32_wrover_ie_n16r8` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_wrover_ie_n16r8.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_wrover_ie_n16r8.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_wrover_ie_n16r8)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).