# Microchip Atmel ATmega128RFA1-ZU 8-bit AVR with 2.4 GHz radio, 128 KB flash, QFN-64

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr_radio/qfn_64/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7F2CHV`** or the three words **sail agree hand**.






## Drawing and model handoff

- **assembly** — Solder paddle to AVSS and connect all individual grounds. Decouple regulated outputs DVDD and AVDD. Tie unused TST to AVSS, CLKI to DVSS. Review RF matching, crystal load and revision errata.
- **board evidence** — SparkFun DEV-11197 U1 pin order consistent, 7/10 RF returns, 8/9 RFP/RFN, 21/22 DVDD, 23/34/44/54/59 3V3, 60 AVDD, 65 GND. Board centre land substantially oversized. Check TST and CLKI termination and silicon revision before assignment.
- **dimensions** — PI Rev A 9 mm square, 0.90 max, 0.25 &#x00D7; 0.40 nominal terminals. Paddle 5.65 &#x00B1;0.10 &#x00D7; 4.75 &#x00B1;0.10.
- **land pattern** — Derived footprint. SparkFun 0.28 &#x00D7; 0.80 perimeter at 4.50 offset. Replace 7.65 square centre land with nominal 5.65 &#x00D7; 4.75 per p. 553. Segmented 12-window stencil about 57% coverage is provisional. Validate mask, vias and paste before fabrication.
- **marking** — SparkFun 11197 board photograph shows MEGA128RFA1 with index upper left. Reproduce family line only. Omit logo, less distinct suffix and production lines. P. 553 establishes pin index.
- **model reference** — PI drawing dimensions at maximum height. Index, mould and plating illustrative. Rectangular paddle omits small edge feature.
- **orientation** — Top view pin 1 upper left, proceeding down left edge. Pin 65 is the exposed AVSS paddle.
- **package reference** — PI QFN-64 tray revision D per p. 552. ZU00 rev F and ZF higher temperature excluded. Generic board does not establish shipping code or revision.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_avr_radio_qfn_64_microchip_atmega128rfa1_zu` |
| Type | IC |
| Package / style | qfn 64 |
| Outline | 9.0 &#x00D7; 9.0 mm |
| Documented pins | 65 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | Up to 16 MHz |
| Memory | 128 KB flash, 16 KB SRAM, 4 KB EEPROM |
| Radio | IEEE 802.15.4 at 2.4 GHz |
| Supply | 1.8&#x2013;3.6 V |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip Atmel ATmega128RFA1-ZU 8-bit AVR with 2.4 GHz radio, 128 KB flash, QFN-64 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.9 mm |
| Length | 9.0 mm |
| Paddle Length | 5.65 mm |
| Paddle Width | 4.75 mm |
| Pitch | 0.5 mm |
| Width | 9.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATmega128RFA1-ZU` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PF2 | bidirectional |
| 2 | PF3 | bidirectional |
| 3 | PF4 | bidirectional |
| 4 | PF5 | bidirectional |
| 5 | PF6 | bidirectional |
| 6 | PF7 | bidirectional |
| 7 | AVSS_RFP | power_in |
| 8 | RFP | bidirectional |
| 9 | RFN | bidirectional |
| 10 | AVSS_RFN | power_in |
| 11 | TST | input |
| 12 | RSTN | input |
| 13 | RSTON | output |
| 14 | PG0 | bidirectional |
| 15 | PG1 | bidirectional |
| 16 | PG2 | bidirectional |
| 17 | PG3/TOSC2 | bidirectional |
| 18 | PG4/TOSC1 | bidirectional |
| 19 | PG5 | bidirectional |
| 20 | DVSS | power_in |
| 21 | DVDD | passive |
| 22 | DVDD | passive |
| 23 | DEVDD | power_in |
| 24 | DVSS | power_in |
| 25 | PD0/SCL | bidirectional |
| 26 | PD1/SDA | bidirectional |
| 27 | PD2/RXD1 | bidirectional |
| 28 | PD3/TXD1 | bidirectional |
| 29 | PD4 | bidirectional |
| 30 | PD5 | bidirectional |
| 31 | PD6 | bidirectional |
| 32 | PD7 | bidirectional |
| 33 | CLKI | input |
| 34 | DEVDD | power_in |
| 35 | DVSS | power_in |
| 36 | PB0/SSN | bidirectional |
| 37 | PB1/SCK | bidirectional |
| 38 | PB2/MOSI | bidirectional |
| 39 | PB3/MISO | bidirectional |
| 40 | PB4 | bidirectional |
| 41 | PB5 | bidirectional |
| 42 | PB6 | bidirectional |
| 43 | PB7 | bidirectional |
| 44 | DEVDD | power_in |
| 45 | DVSS | power_in |
| 46 | PE0/RXD0 | bidirectional |
| 47 | PE1/TXD0 | bidirectional |
| 48 | PE2 | bidirectional |
| 49 | PE3 | bidirectional |
| 50 | PE4 | bidirectional |
| 51 | PE5 | bidirectional |
| 52 | PE6 | bidirectional |
| 53 | PE7 | bidirectional |
| 54 | DEVDD | power_in |
| 55 | DVSS | power_in |
| 56 | XTAL2 | output |
| 57 | XTAL1 | input |
| 58 | AVSS | power_in |
| 59 | EVDD | power_in |
| 60 | AVDD | passive |
| 61 | AVSS | power_in |
| 62 | AREF | passive |
| 63 | PF0 | bidirectional |
| 64 | PF1 | bidirectional |
| 65 | EP/AVSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/ATMEGA128RFA1)



Atmel 8266F-MCU Wireless-09/14 pp. 2&#x2013;7, 552&#x2013;553. SparkFun 11197 https://cdn.sparkfun.com/assets/parts/6/7/5/9/11197-01a.jpg saved in queue/301_600/evidence/506/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_avr_radio_qfn_64_microchip_atmega128rfa1_zu)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_avr_radio` |
| 5 | `qfn_64` |
| 14 | `microchip` |
| 15 | `atmega128rfa1_zu` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_avr_radio_qfn_64_microchip_atmega128rfa1_zu.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_avr_radio_qfn_64_microchip_atmega128rfa1_zu.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_avr_radio_qfn_64_microchip_atmega128rfa1_zu)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr_radio/qfn_64/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).