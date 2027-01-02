# Espressif ESP32-WROOM-32D-N4 Wi-Fi and Bluetooth module, 4 MB flash, PCB antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`762V6S`** or the three words **response submit prepare**.






## Drawing and model handoff

- **assembly** — Hold assembly for stocked order, flash size and shield verification. Review pad and stencil variants, board face, antenna clearance, EN timing and boot straps.
- **board evidence** — 10 SparkFun IC-15676 sites. Five standard and two DFM_PASTE with 18 mm row spacing, three NARROW at 16.476 mm. All have nine 1.33 mm ground squares. Pins 1, 15, 38 and centre grounded, 2 on 3V3, 17&#x2013;22 and 32 open. Board strings do not establish flash size.
- **dimensions** — Fig. 8 gives 18 &#x00D7; 25.5 &#x00D7; 3.10 mm &#x00B1;0.15, PCB 0.80, antenna region 6.19, shield 15.80 &#x00D7; 17.60 and 3.60 square underside pad.
- **land pattern** — Fig. 11 and KiCad 14+10+14 lands 1.50 &#x00D7; 0.90 on 1.27 pitch. Rows 17.50 apart. KiCad pad 39 includes a common 3.8 square, nine 0.90 lands at 1.4 pitch and vias. Review stencil and antenna keepout.
- **marking** — C473012 front photo shows ESP32-WROOM-32D upright below the brand. Omit branding, approvals, QR and variable codes. No memory suffix on the shield.
- **model reference** — No exact KiCad STEP installed. Fig. 8 shield, carrier, underside ground and castellations. Approximate antenna trace under dark solder mask, plating and corner radii. Display only.
- **orientation** — Antenna up. Pin 1 is the upper left castellation. The small shield hole is near the lower left. Keep pins 17&#x2013;22 for internal flash and pin 32 open.
- **package reference** — 32D PCB antenna, 38 edge contacts and underside ground. Match the D suffix. Other memory options and the shorter coax version require separate review.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif |
| OOMP ID | `electronic_module_wifi_espressif_esp32_wroom_32d_n4` |
| Type | Module |
| Package / style | wifi |
| Outline | 18 &#x00D7; 25.5 mm |
| Documented pins | 39 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Chip | ESP32-D0WD up to 240 MHz, 4 MB SPI flash |
| Lifecycle | Not recommended for new designs |
| Radio | 2.4 GHz 802.11 b/g/n, Bluetooth Classic and LE, integrated PCB antenna |
| Supply | 3.0&#x2013;3.6 V, nominal 3.3 V, external supply capable of at least 500 mA |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Espressif ESP32-WROOM-32D-N4 Wi-Fi and Bluetooth module, 4 MB flash, PCB antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Length | 6.19 mm |
| Height | 3.1 mm |
| Length | 18 mm |
| Pcb Thickness | 0.8 mm |
| Pitch | 1.27 mm |
| Shield Length | 15.8 mm |
| Shield Width | 17.6 mm |
| Width | 25.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-WROOM-32D-N4` |
| JLCPCB | [`C473012`](https://jlcpcb.com/partdetail/C473012) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | VDD | power_in |
| 3 | EN | input |
| 4 | SENSOR_VP | input |
| 5 | SENSOR_VN | input |
| 6 | IO34 | input |
| 7 | IO35 | input |
| 8 | IO32 | bidirectional |
| 9 | IO33 | bidirectional |
| 10 | IO25 | bidirectional |
| 11 | IO26 | bidirectional |
| 12 | IO27 | bidirectional |
| 13 | IO14 | bidirectional |
| 14 | IO12 | bidirectional |
| 15 | GND | passive |
| 16 | IO13 | bidirectional |
| 17 | SHD/SD2 | bidirectional |
| 18 | SWP/SD3 | bidirectional |
| 19 | SCS/CMD | bidirectional |
| 20 | SCK/CLK | bidirectional |
| 21 | SDO/SD0 | bidirectional |
| 22 | SDI/SD1 | bidirectional |
| 23 | IO15 | bidirectional |
| 24 | IO2 | bidirectional |
| 25 | IO0 | bidirectional |
| 26 | IO4 | bidirectional |
| 27 | IO16 | bidirectional |
| 28 | IO17 | bidirectional |
| 29 | IO5 | bidirectional |
| 30 | IO18 | bidirectional |
| 31 | IO19 | bidirectional |
| 32 | NC | no_connect |
| 33 | IO21 | bidirectional |
| 34 | RXD0/IO3 | bidirectional |
| 35 | TXD0/IO1 | bidirectional |
| 36 | IO22 | bidirectional |
| 37 | IO23 | bidirectional |
| 38 | GND | passive |
| 39 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Espressif ESP32-WROOM-32D and ESP32-WROOM-32U v2.8 pp. 3, 8&#x2013;10, 26, 36, 40. Table 1 covers the standard 4 MB 32D. LCSC C473012 identifies the N4 order. Saved photo at queue/601_1100/evidence/606/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_espressif_esp32_wroom_32d_n4)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `espressif` |
| 15 | `esp32_wroom_32d_n4` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_espressif_esp32_wroom_32d_n4.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_espressif_esp32_wroom_32d_n4.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_espressif_esp32_wroom_32d_n4)



[Browse this category](../../navigation/electronic/module/wifi/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).