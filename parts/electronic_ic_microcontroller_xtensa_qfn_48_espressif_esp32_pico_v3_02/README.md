# Espressif ESP32-PICO-V3-02 dual-core Xtensa Wi-Fi and Bluetooth SiP, 8 MB flash and 2 MB PSRAM, QFN-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/xtensa/qfn_48/espressif/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6HEN1W`** or the three words **plate fancy fatigue**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify antenna matching, flash and PSRAM pin reservations, boot straps, pad 49 vias and stencil. Do not float EN 9. Confirm straps IO12, IO0, IO2, IO15 and IO5. Review EP bevel, mask and vias against Fig. 6 before fabrication.
- **board evidence** — Rank 1029. Adafruit QT Py X2 ESP-32-PICO-V3-02 on bottom MR180 with 48 contacts at 0.5 mm pitch plus 4.5 mm square GND 49. 2 LNA_IN, 9 CHIP_PU, 23 IO0, 25 NC, 26 VDD_SDIO unconnected. Do not substitute PICO-D4 or generic V3. Original peripheral copper length 0.80 mm with pad 19 offset 0.05 mm left of nominal. All other pad centres agree. Custom copper follows Fig. 6. Do not substitute the generic EP5.3 footprint.
- **dimensions** — 7.00 &#x00B1;0.10 mm square, 1.11 &#x00B1;0.10 mm high, EP 4.95 &#x00B1;0.10 mm square. 48 contacts on 0.50 mm pitch.
- **land pattern** — Fig. 6. Peripheral pads 0.68 &#x00D7; 0.25 mm with R0.05 on 6.73 mm opposing centres, 0.05 mm mask expansion. Square 4.5 mm ground pad 49 follows source board without Fig. 6 C0.5 corner cut. Proposed mask opening 4.2 mm and 16 &#x00D7; 0.83 mm square paste apertures at 62.5% of opening require process review. Board-level ground vias &#x00D8;0.25 per Fig. 6 omitted.
- **marking** — Fig. 5 identifies the pin 1 corner only. No text, logo, date or tracking codes pending exact marking evidence.
- **model reference** — Espressif p. 25 Fig. 5 nominal outline and underside including chamfered paddle and inset contacts. Index recess and finish illustrative.
- **orientation** — Pin 1 upper left in package top view, numbers increase down left edge. Pin 49 GND at centre.
- **package reference** — Espressif Fig. 5, QFN-48 SiP with exposed ground paddle. Pins 4, 43 and 46 are supply inputs stacked as passive in KiCad. Pins 25, 35, 36, 44, 45, 47 and 48 are NC.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Espressif Systems |
| OOMP ID | `electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02` |
| Type | IC |
| Package / style | qfn 48 |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cpu | Dual-core Xtensa LX6 up to 240 MHz, onboard 40 MHz crystal |
| Memory | 520 KB SRAM, 8 MB embedded flash, 2 MB embedded PSRAM |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Radio | 2.4 GHz IEEE 802.11 b/g/n, Bluetooth 4.2 BR/EDR and LE |
| Reserved | Pins 28 and 29 connect PSRAM, 30 and 31 connect flash. VDD_SDIO 26 is an output via 6 &#x03A9; from VDD3P3_RTC. |
| Supply | 3.0&#x2013;3.6 V, nominal 3.3 V. Allow at least 500 mA. |





## Engineering drawings


[![Espressif ESP32-PICO-V3-02 dual-core Xtensa Wi-Fi and Bluetooth SiP, 8 MB flash and 2 MB PSRAM, QFN-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 4.95 mm |
| Height | 1.11 mm |
| Length | 7.0 mm |
| Pitch | 0.5 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.25 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ESP32-PICO-V3-02` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDDA | power_in |
| 2 | LNA_IN | bidirectional |
| 3 | VDDA3P3 | power_in |
| 4 | VDDA3P3 | passive |
| 5 | SENSOR_VP | input |
| 6 | SENSOR_CAPP | input |
| 7 | SENSOR_CAPN | input |
| 8 | SENSOR_VN | input |
| 9 | EN | input |
| 10 | IO34 | input |
| 11 | IO35 | input |
| 12 | IO32 | bidirectional |
| 13 | IO33 | bidirectional |
| 14 | IO25 | bidirectional |
| 15 | IO26 | bidirectional |
| 16 | IO27 | bidirectional |
| 17 | IO14 | bidirectional |
| 18 | IO12 | bidirectional |
| 19 | VDD3P3_RTC | power_in |
| 20 | IO13 | bidirectional |
| 21 | IO15 | bidirectional |
| 22 | IO2 | bidirectional |
| 23 | IO0 | bidirectional |
| 24 | IO4 | bidirectional |
| 25 | NC | no_connect |
| 26 | VDD_SDIO | power_out |
| 27 | IO20 | bidirectional |
| 28 | IO9/PSRAM-~{CS} | bidirectional |
| 29 | IO10/PSRAM-CLK | bidirectional |
| 30 | CMD | bidirectional |
| 31 | CLK | bidirectional |
| 32 | SD0/IO7 | bidirectional |
| 33 | IO8 | bidirectional |
| 34 | IO5 | bidirectional |
| 35 | NC | no_connect |
| 36 | NC | no_connect |
| 37 | VDD3P3_CPU | power_in |
| 38 | IO19 | bidirectional |
| 39 | IO22 | bidirectional |
| 40 | U0RXD/IO3 | bidirectional |
| 41 | U0TXD/IO1 | bidirectional |
| 42 | IO21 | bidirectional |
| 43 | VDDA | passive |
| 44 | XTAL_N_NC | no_connect |
| 45 | XTAL_P_NC | no_connect |
| 46 | VDDA | passive |
| 47 | CAP2_NC | no_connect |
| 48 | CAP1_NC | no_connect |
| 49 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/espressif-systems/ESP32-PICO-V3-02/14553012)



Espressif ESP32-PICO-V3-02 v1.0 via Mouser. Overview p. 3, pin map and configuration pp. 10&#x2013;15, package and land pattern Figs. 5&#x2013;6 pp. 25&#x2013;26.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `xtensa` |
| 5 | `qfn_48` |
| 14 | `espressif` |
| 15 | `esp32_pico_v3_02` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02)



[Browse this category](../../navigation/electronic/ic/microcontroller/xtensa/qfn_48/espressif/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).