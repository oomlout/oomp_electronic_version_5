# Module ESP32-S2-WROVER WIFI

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`19F7OW`** or the three words **cake rate dignity**.






## Drawing and model handoff

- **antenna** — PCB antenna with keepout zone; see datasheet pp. 9 and 25.
- **dimensions** — 31.0 &#x00B1;0.2 &#x00D7; 18.0 &#x00B1;0.2 &#x00D7; 3.3 &#x00B1;0.15 mm module.
- **marking** — Verify the actual shield marking for this exact PCB-antenna variant; serial and certification markings may vary.
- **model reference** — KiCad RF_Module:ESP32-S2-WROVER references RF_Module.3dshapes/ESP32-S2-WROVER.step; inspect actual file and hash before accepting.
- **package reference** — Espressif datasheet pp. 23 and 25, figures 8 and 10.
- **terminals** — 42 castellated terminals and exposed ground pad 43; see datasheet pp. 9&#x2013;11 and 25.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif Systems |
| OOMP ID | `electronic_module_wifi_espressif_esp32_s2_wrover` |
| Type | Module |
| Package / style | wifi |
| Outline | 31.0 &#x00D7; 18.0 mm |
| Documented pins | 43 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Flash | 4 MB |
| Lifecycle | End of life |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Psram | 2 MB |
| Supply current | external supply must deliver at least 0.5 A |
| Supply voltage | 3.0&#x2013;3.6 V, 3.3 V typical |
| Wireless | 2.4 GHz Wi-Fi |





## Engineering drawings


[![Module ESP32-S2-WROVER WIFI A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

ESP32-S2-WROVER (PCB antenna) is end-of-life according to manufacturer datasheet v1.4; WROVER-I has an external antenna connector and is a different variant.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.3 mm |
| Length | 31.0 mm |
| Width | 18.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-S2-WROVER` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power |
| 2 | 3V3 | power |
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
| 26 | GND | power |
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
| 37 | TXD0 | bidirectional |
| 38 | RXD0 | bidirectional |
| 39 | IO45 | bidirectional |
| 40 | IO46 | input |
| 41 | EN | input |
| 42 | GND | power |
| 43 | GND | power |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.espressif.com/en/products/modules/esp32-s2)



Espressif ESP32-S2-WROVER & WROVER-I datasheet v1.4: p. 3 identifies the PCB-antenna WROVER, 4 MB flash, 2 MB PSRAM and end-of-life status; pp. 9&#x2013;11 give the pinout, p. 14 operating limits, p. 23 dimensions, and p. 25 land pattern. Figure 3 labels the exposed ground as pin 43.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_s2_wrover)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 4 | `espressif` |
| 5 | `esp32_s2_wrover` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_s2_wrover.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_s2_wrover.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_s2_wrover)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).