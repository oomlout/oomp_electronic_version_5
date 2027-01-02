# Atmel ATWINC1500-MR210PA 2.4 GHz 802.11 b/g/n Wi-Fi module with PCB antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/atmel/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5780PT`** or the three words **luxury enlist dumb**.






## Drawing and model handoff

- **assembly** — Assembly hold. Confirm fitted PA revision and firmware, SPI_CFG strap, reset and enable bias, underside and stencil, host all-layer RF clearance and actual PCB thickness. The Feather front restrict box alone does not establish compliance.
- **board evidence** — Adafruit Feather M0 WiFi X4, EAGLE ATWINC1500_MR210PA R270. J1&#x2013;J28 centres match the drawing within 0.020 mm after rotation and translation. J4 reset D4, J11 WAKE, J13 IRQ D7, J15 MOSI, J16 CS D8, J17 MISO, J18 SCK, J22 CHIP_EN D2. J9/12/28 ground, J20/23 at 3.3 V. J26/27 indicator nets. Host J10 tied directly to 3.3 V and R4/R9 are 100 k&#x03A9; pull-downs. Original lands 0.50 &#x00D7; 1.50 plus 3.70 square MTGND differ from Atmel p. 21.
- **dimensions** — Use the 21.72 &#x00D7; 14.73 mm engineering outline over the rounded dimensions on pp. 1 and 5. The 0.813 board and 2.54 shield total 3.353 mm.
- **land pattern** — Atmel p. 21, top view. 28 lands 0.80 &#x00D7; 1.90 on 1.016 pitch with gaps. J1&#x2013;9 along bottom, J10&#x2013;19 across top and J20&#x2013;28 on left. No central land shown. CAD keepout covers only the outer copper layers under the module. Extend the metal-free area on the host PCB before layout release.
- **marking** — Figure 1-1 describes the ordering code. No literal printed legend or lot code confirmed. Leave the shield blank.
- **model reference** — Display approximation of Figure 3-2. Simplified castellations, shield tabs and illustrative printed antenna. Film, solder and finishes unverified. Do not copy the antenna for RF design.
- **orientation** — Top view, antenna to the right. J1 is the leftmost contact of the lower row. Pin numbers follow the J suffix.
- **package reference** — Atmel-42376C, Figures 3-1, 3-2 and 11-1. MR210PA with PCB antenna.
- **rf placement** — Centre a 22 mm metal-free span along the host board edge under the antenna on every layer, 5 mm deep plus any module setback. Keep the antenna over 1.5 mm PCB near the edge. Avoid overhang, shields, metal objects and nearby RF noise sources.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Atmel |
| OOMP ID | `electronic_module_wifi_atmel_atwinc1500_mr210pa` |
| Type | Module |
| Package / style | wifi |
| Outline | 21.72 &#x00D7; 14.73 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Radio | Single-stream 2.4 GHz IEEE 802.11 b/g/n, 20 MHz, PCB antenna. ATWINC1500A with 4 Mbit flash per p. 10. |
| Reserved | Leave Atmel debug I&#x00B2;C pins 2/3, NC pins 5&#x2013;8 and 25 and core test point 24 open. GPIO_1 pin 21 is type I in Table 3-1. |
| Sequence | Start VBATT first or with VDDIO, enable CHIP_EN once supplied, then release RESET_N &#x2265;5 ms later. Hold both signals low at startup. Use 1 M&#x03A9; pull-downs if tri-stated. Assert reset and disable before VDDIO falls. Drop VBATT last or with VDDIO. |
| Spi | SPI slave mode 0, select low. Tie SPI_CFG to VDDIO via 1 M&#x03A9;. Observe all Table 7-2 timing limits including 15 ns minimum high and low periods, even though the frequency row lists 48 MHz. |
| Supply voltage | VBATT pin 20 at 3.0&#x2013;4.2 V and VDDIO pin 23 at 2.7&#x2013;3.6 V matching host logic. Connect grounds 9, 12 and 28. |





## Engineering drawings


[![Atmel ATWINC1500-MR210PA 2.4 GHz 802.11 b/g/n Wi-Fi module with PCB antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.353 mm |
| Land Length | 1.9 mm |
| Land Width | 0.8 mm |
| Lead Pitch | 1.016 mm |
| Length | 21.72 mm |
| Pcb Thickness | 0.813 mm |
| Shield Height | 2.54 mm |
| Shield Length | 13.66 mm |
| Shield Width | 12.7 mm |
| Width | 14.73 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATWINC1500-MR210PA` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GPIO_18 | bidirectional |
| 2 | I2C_SCL_DBG | bidirectional |
| 3 | I2C_SDA_DBG | bidirectional |
| 4 | RESET_N | input |
| 5 | NC | no_connect |
| 6 | NC | no_connect |
| 7 | NC | no_connect |
| 8 | NC | no_connect |
| 9 | GND_1 | power_in |
| 10 | SPI_CFG | input |
| 11 | WAKE | input |
| 12 | GND_2 | power_in |
| 13 | IRQN | output |
| 14 | UART_TXD | output |
| 15 | SPI_RXD/MOSI | input |
| 16 | SPI_SSN | input |
| 17 | SPI_TXD/MISO | output |
| 18 | SPI_SCK | input |
| 19 | UART_RXD | input |
| 20 | VBATT | power_in |
| 21 | GPIO_1 | input |
| 22 | CHIP_EN | input |
| 23 | VDDIO | power_in |
| 24 | 1P3V_TP | no_connect |
| 25 | NC | no_connect |
| 26 | GPIO_15 | bidirectional |
| 27 | GPIO_16 | bidirectional |
| 28 | GND_3 | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://ww1.microchip.com/downloads/en/DeviceDoc/atmel-42376-smartconnect-winc1500-mr210pa_datasheet.pdf)



Atmel-42376C, March 2015. Table 1-1 on p. 5 confirms order ATWINC1500-MR210PA. Pinout pp. 7&#x2013;8, outline p. 9, rails and 4 Mbit flash p. 10, SPI p. 15, power sequence p. 18, land pattern and RF placement pp. 21&#x2013;22.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_atmel_atwinc1500_mr210pa)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 14 | `atmel` |
| 15 | `atwinc1500_mr210pa` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_atmel_atwinc1500_mr210pa.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_atmel_atwinc1500_mr210pa.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_atmel_atwinc1500_mr210pa)



[Browse this category](../../navigation/electronic/module/wifi/atmel/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).