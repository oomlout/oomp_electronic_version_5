# SIMCom SIM5320A American 3G cellular and GPS module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/cellular_3g/simcom/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`42JBHT`** or the three words **hair mystery essay**.






## Drawing and model handoff

- **assembly** — Verify speaker polarity, RESET_5V actual level, UART levels, VBAT current peaks and antenna routing. Check 3G service availability. Do not assign to European builds.
- **board evidence** — FONA 3G U1 generic SIM5320. Adafruit 2687 confirms A for the American build only. Pin 21 on SPEAKER+ and 22 on SPEAKER- conflict with Table 3 SPK_M and SPK_P.
- **dimensions** — 30 mm square, 1.2 mm substrate and 1.7 mm shield stack. Nominal 28.34 mm shield.
- **land pattern** — Rank 279 1.8 &#x00D7; 0.6 mm at &#x00B1;15 mm with 1 mm pitch. Compare Fig. 7 before release, including rounded ends and keepouts. Review paste separately.
- **marking** — Adafruit https://cdn-shop.adafruit.com/970x728/2687-07.jpg shows SIM5320A at upper right of paper label. Omit serial, IMEI, barcodes, certification and variable revision fields.
- **model reference** — SIMCom Figs. 4&#x2013;6 and Adafruit photo. Green laminate, simplified edge plating, chamfered shield, two-tone label. Internal vias and details illustrative.
- **orientation** — Top view with shield chamfer at upper left. Pin 1 on left, 5.5 mm below top.
- **package reference** — SIM5320A American version with 80 perimeter contacts. Adafruit product 2687.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SIMCom |
| OOMP ID | `electronic_module_cellular_3g_simcom_sim5320a` |
| Type | Module |
| Package / style | cellular 3g |
| Outline | 30 &#x00D7; 30 mm |
| Documented pins | 80 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Positioning | GPS |
| Radio | WCDMA 850/1900 MHz and quad-band GSM |
| Sim | 1.8 or 3 V |
| Supply voltage | 3.3 to 4.2 V |





## Engineering drawings


[![SIMCom SIM5320A American 3G cellular and GPS module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.9 mm |
| Lead Pitch | 1 mm |
| Length | 30 mm |
| Width | 30 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SIM5320A` |
| JLCPCB | [`C126251`](https://jlcpcb.com/partdetail/C126251) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | power_in |
| 3 | POWER_ON | input |
| 4 | RESET | input |
| 5 | GND | power_in |
| 6 | SPI_CLK | output |
| 7 | SPI_MISO_DATA | input |
| 8 | SPI_MOSI_DATA | output |
| 9 | SPI_CS_N | output |
| 10 | GND | power_in |
| 11 | USB_VBUS | input |
| 12 | USB_DM | bidirectional |
| 13 | USB_DP | bidirectional |
| 14 | GND | power_in |
| 15 | RESERVED | no_connect |
| 16 | RESERVED | no_connect |
| 17 | USIM_DATA | bidirectional |
| 18 | USIM_RESET | output |
| 19 | USIM_CLK | output |
| 20 | V_USIM | power_out |
| 21 | SPK_M | output |
| 22 | SPK_P | output |
| 23 | MIC1P | input |
| 24 | MIC1N | input |
| 25 | EAR1N | output |
| 26 | EAR1P | output |
| 27 | KEYSENSE_N1 | input |
| 28 | KEYSENSE_N0 | input |
| 29 | KEYPAD_0 | output |
| 30 | KEYPAD_2 | output |
| 31 | KEYSENSE_N2 | input |
| 32 | KEYSENSE_N3 | input |
| 33 | KEYPAD_1 | output |
| 34 | KEYPAD_4 | output |
| 35 | KEYPAD_3 | output |
| 36 | KEYSENSE_N4 | input |
| 37 | GND | power_in |
| 38 | VBAT_BB | power_in |
| 39 | VBAT_BB | power_in |
| 40 | GND | power_in |
| 41 | GND | power_in |
| 42 | VRTC | bidirectional |
| 43 | GND | power_in |
| 44 | VREG_AUX | power_out |
| 45 | CURRENT_SINK | open_collector |
| 46 | ADC2 | input |
| 47 | ADC1 | input |
| 48 | GPIO44 | bidirectional |
| 49 | GPIO40 | output |
| 50 | GPIO43 | bidirectional |
| 51 | GPIO1 | output |
| 52 | GPIO41 | bidirectional |
| 53 | GPIO42 | bidirectional |
| 54 | GPIO4 | input |
| 55 | I2C_SCL | output |
| 56 | I2C_SDA | bidirectional |
| 57 | GND | power_in |
| 58 | GND | power_in |
| 59 | MAIN_ANT | passive |
| 60 | GND | power_in |
| 61 | GND | power_in |
| 62 | VBAT_RF | power_in |
| 63 | VBAT_RF | power_in |
| 64 | GND | power_in |
| 65 | GND | power_in |
| 66 | UART_RTS | input |
| 67 | UART_CTS | output |
| 68 | UART_RXD | input |
| 69 | UART_RI | output |
| 70 | UART_DCD | output |
| 71 | UART_TXD | output |
| 72 | UART_DTR | input |
| 73 | PCM_DOUT | output |
| 74 | PCM_DIN | input |
| 75 | PCM_SYNC | input |
| 76 | PCM_CLK | output |
| 77 | GND | power_in |
| 78 | GND | power_in |
| 79 | GPS_ANT | passive |
| 80 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



SIMCom SIM5320 Hardware Design V1.07 pp. 10, 14&#x2013;19. Confirm redistribution rights for the confidential-marked manual before publication.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_cellular_3g_simcom_sim5320a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `cellular_3g` |
| 14 | `simcom` |
| 15 | `sim5320a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_cellular_3g_simcom_sim5320a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_cellular_3g_simcom_sim5320a.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_cellular_3g_simcom_sim5320a)



[Browse this category](../../navigation/electronic/module/cellular_3g/simcom/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).