# u-blox NORA-W306-00B RTL8720DF dual-band Wi-Fi and Bluetooth LE module with PCB antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/bluetooth/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`MAKBPS`** or the three words **average water surge**.






## Drawing and model handoff

- **assembly** — Place centrally on PCB edge. Review Fig. 7 nominal 8 &#x00D7; 3.54 ground cutout against stepped Fig. 8 (X 4.70, 7.10, 7.90 and |Y| 4.10, 3.00). Apply manually across board layers, preserve L/M grounds. Allow 10 mm clearance to metal and casing. Check boot straps and supply transients.
- **board evidence** — Thing Plus U1 IC-17585 R90. All 82 positions and nets checked. Three 3.3V and 19 grounds including six L/M grounds. A5/A6 log, H2/J2 SWD, J3 reset, C1/C2 SDA/SCL, F8/F9/G8/G9 SPI0.
- **dimensions** — Fig. 5. 14.30 (+0.35/&#x2212;0.20) &#x00D7; 10.40 &#x00B1;0.20 &#x00D7; 1.90 &#x00B1;0.10. PCB 0.47 &#x00B1;0.05, label 8 &#x00D7; 8.
- **land pattern** — Fig. 3 and integration Fig. 8. 82 square 0.6 lands. Inner rows offset &#x00B1;0.55. NSMD +0.05 proposal, 1:1 paste and 100&#x2013;120 &#x00B5;m typical stencil. Stepped RF keepout requires board layout.
- **marking** — WRL-21637 photograph shows NORA-W306 along right side of label, reading upward with antenna at right. Red dot near A1. Exclude revision, production fields, MAC, logo and data matrix.
- **model reference** — Figs. 5 and 9 with SparkFun photo. Shield tabs, label placement, mask colour, antenna and chip passives representative only.
- **orientation** — Top Fig. 2 antenna right. A1 VSS lower left. F column X=0. No I column. Leave K9 open on W306 per integration Table 1 and board. Table 6 ANT references W361, inconsistent with ordering table.
- **package reference** — Table 24 NORA-W306-00B with integral trace. W301 uses external antenna.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_wifi_bluetooth_u_blox_nora_w306_00b` |
| Type | Module |
| Package / style | wifi |
| Outline | 14.3 &#x00D7; 10.4 mm |
| Documented pins | 82 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Integral PCB trace |
| Boot | Review A5 UART_DL, B1 SPS_SEL and H2 BL_EN at reset |
| Processor | Realtek RTL8720DF open CPU |
| Radio | 2.4 and 5 GHz 802.11a/b/g/n Wi-Fi and Bluetooth LE 5.3 |
| Supply voltage | 3.0&#x2013;3.6 V nominal 3.3 V on A7, A8, B7 |
| Temperature | &#x2212;40 to +105 &#x00B0;C |





## Engineering drawings


[![u-blox NORA-W306-00B RTL8720DF dual-band Wi-Fi and Bluetooth LE module with PCB antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Pitch | 1.5 mm |
| Height | 1.9 mm |
| Land Side | 0.6 mm |
| Length | 14.3 mm |
| Maximum Height | 2.0 mm |
| Origin To Body Centre X | 0.9 mm |
| Pcb Thickness | 0.47 mm |
| Primary Pitch | 1.1 mm |
| Width | 10.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NORA-W306-00B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | VSS | power_in |
| A2 | NC | no_connect |
| A3 | NC | no_connect |
| A4 | NC | no_connect |
| A5 | PA7/UART_LOG_TXD/UART_DL | bidirectional |
| A6 | PA8/UART_LOG_RXD | bidirectional |
| A7 | VDD | power_in |
| A8 | VDD | power_in |
| A9 | VSS | power_in |
| B1 | PA30/SPS_SEL | bidirectional |
| B2 | VSS | power_in |
| B3 | PA28 | bidirectional |
| B4 | NC | no_connect |
| B5 | NC | no_connect |
| B6 | NC | no_connect |
| B7 | VDD | power_in |
| B8 | VSS | power_in |
| B9 | NC | no_connect |
| C1 | PA26/SDA/HSDP | bidirectional |
| C2 | PA25/SCL/HSDM | bidirectional |
| C4 | NC | no_connect |
| C5 | NC | no_connect |
| C6 | NC | no_connect |
| C8 | PB23/EXT_32K | bidirectional |
| C9 | NC | no_connect |
| D1 | NC | no_connect |
| D2 | NC | no_connect |
| D3 | NC | no_connect |
| D7 | NC | no_connect |
| D8 | PB1/LP_UART_TXD | bidirectional |
| D9 | NC | no_connect |
| E1 | NC | no_connect |
| E2 | NC | no_connect |
| E3 | NC | no_connect |
| E4 | VSS | power_in |
| E5 | VSS | power_in |
| E7 | NC | no_connect |
| E8 | PB2/LP_UART_RXD | bidirectional |
| E9 | PB22 | bidirectional |
| F1 | NC | no_connect |
| F2 | NC | no_connect |
| F3 | NC | no_connect |
| F4 | VSS | power_in |
| F5 | VSS | power_in |
| F7 | NC | no_connect |
| F8 | PB21/SPI0_CS | bidirectional |
| F9 | PB20/SPI0_CLK | bidirectional |
| G1 | NC | no_connect |
| G2 | NC | no_connect |
| G3 | NC | no_connect |
| G4 | NC | no_connect |
| G5 | NC | no_connect |
| G7 | NC | no_connect |
| G8 | PB19/SPI0_MISO | bidirectional |
| G9 | PB18/SPI0_MOSI | bidirectional |
| H1 | NC | no_connect |
| H2 | PA27/SWD_DATA/BL_EN | bidirectional |
| H3 | NC | no_connect |
| H7 | NC | no_connect |
| H8 | PA15/SPI1_CS | bidirectional |
| H9 | PA14/SPI1_CLK | bidirectional |
| J1 | NC | no_connect |
| J2 | PB3/SWD_CLK | bidirectional |
| J3 | ~{RESET} | input |
| J4 | NC | no_connect |
| J5 | NC | no_connect |
| J7 | NC | no_connect |
| J8 | PA13/SPI1_MISO | bidirectional |
| J9 | PA12/SPI1_MOSI | bidirectional |
| K1 | NC | no_connect |
| K2 | VSS | power_in |
| K3 | VSS | power_in |
| K5 | VSS | power_in |
| K7 | VSS | power_in |
| K8 | VSS | power_in |
| K9 | NC | no_connect |
| L1 | VSS | power_in |
| L9 | VSS | power_in |
| M1 | VSS | power_in |
| M2 | VSS | power_in |
| M8 | VSS | power_in |
| M9 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-thing-plus-nora-w306.html)



u-blox UBX-22021117 R05 pp. 2, 15&#x2013;20, 26&#x2013;27, 33. Companion UBX-22021119 R04 pp. 7, 24&#x2013;27 saved to evidence/860/integration.pdf via SparkFun WRL-21637.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_bluetooth_u_blox_nora_w306_00b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 4 | `bluetooth` |
| 14 | `u_blox` |
| 15 | `nora_w306_00b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_bluetooth_u_blox_nora_w306_00b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_bluetooth_u_blox_nora_w306_00b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_bluetooth_u_blox_nora_w306_00b)



[Browse this category](../../navigation/electronic/module/wifi/bluetooth/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).