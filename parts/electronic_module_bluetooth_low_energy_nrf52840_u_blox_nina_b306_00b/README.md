# u-blox NINA-B306-00B nRF52840 Bluetooth LE module with PCB antenna and low-frequency crystal

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf52840/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`GDBOEN`** or the three words **arm desert country**.






## Drawing and model handoff

- **assembly** — Review board layers, stencil and edge position. Ground under module except antenna cutout. Extend ground &#x2265;10 mm both sides, keep metal and casing &#x2265;10 mm away. Check radio-sensitive GPIO drive and speed, NFC mode and crystal-specific firmware.
- **board evidence** — Thing Plus U2 IC-16760 all 71 pads match after 180&#x00B0; rotation. 9/10 3.3V, 11/15 SWD, 13 open, 31 via FB1 to V_USB, 42/43 SCL/SDA, 54/55 USB +/&#x2212;, all EGP and EAGP grounded.
- **dimensions** — Figures 15&#x2013;16 and Table 25. 10 &#x00D7; 15 (+0.20/&#x2212;0.10) &#x00D7; 2.23 (+0.40/&#x2212;0.20) mm. Shield step and 7.5 square label.
- **land pattern** — Table 25 lands, NSMD +0.05 per side and 1:1 paste per integration p. 42. Apply 8.0 &#x00D7; 3.1 ground cutout centred at (0, 5.95) on board per Fig. 14, tangent to EAGP. Board rule required, no cutout embedded.
- **marking** — Photo rotated 180&#x00B0; reads MODEL:NINA-B306 with 00B-00 above. Show NINA-B306 and red pin-one dot only. Omit logo, serial matrix, date and lot codes.
- **model reference** — Figs. 15 and 23 plus WRL-20854 photograph. Label position and metal lid approximate. Green antenna traces and passives illustrative only.
- **orientation** — Fig. 4 top, PCB antenna down, 1 top left, 13 unused on B306. 56&#x2013;67 EGP and 68&#x2013;71 EAGP local SparkFun numbers for ground lands. Table 7 default GPIO functions are configurable.
- **package reference** — NINA-B306-00B per 00B-00 on WRL-20854 photo. Exclude cost-reduced 01B and locked B316. SparkFun bootloader is board-specific.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 10.0 &#x00D7; 15.0 mm |
| Documented pins | 71 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | Internal 32.768 kHz crystal on 00B |
| Processor | nRF52840 open CPU, 64 MHz, 1 MB flash and 256 KB RAM |
| Radio | Bluetooth 5 LE, 2.4 GHz integral PCB antenna |
| Supply voltage | 1.7&#x2013;3.6 V, nominal 3.3 V. Tie VCC_IO to VCC. |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Usb | VBUS 5 V required for USB |





## Engineering drawings


[![u-blox NINA-B306-00B nRF52840 Bluetooth LE module with PCB antenna and low-frequency crystal A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Cutout Depth | 3.1 mm |
| Antenna Cutout Width | 8.0 mm |
| Ground Pitch | 1.15 mm |
| Height | 2.23 mm |
| Inner Pitch | 1.1 mm |
| Length | 10.0 mm |
| Maximum Height | 2.63 mm |
| Outer Pitch | 1.0 mm |
| Width | 15.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NINA-B306-00B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IO1/P0.13 | bidirectional |
| 2 | IO2/P0.14 | bidirectional |
| 3 | IO3/P0.15 | bidirectional |
| 4 | IO4/P0.16 | bidirectional |
| 5 | IO5/P0.24 | bidirectional |
| 6 | GND | power_in |
| 7 | IO7/P0.25 | bidirectional |
| 8 | SWO/TRACE_D0/IO8/P1.00 | bidirectional |
| 9 | VCC_IO | power_in |
| 10 | VCC | power_in |
| 11 | SWDCLK | input |
| 12 | GND | power_in |
| 13 | NC | no_connect |
| 14 | GND | power_in |
| 15 | SWDIO | bidirectional |
| 16 | IO16/P0.03 | bidirectional |
| 17 | IO17/P0.28 | bidirectional |
| 18 | IO18/P0.02 | bidirectional |
| 19 | ~{RESET}/P0.18 | bidirectional |
| 20 | IO20/P0.31 | bidirectional |
| 21 | IO21/P1.12 | bidirectional |
| 22 | IO22/P1.13 | bidirectional |
| 23 | IO23/P0.29 | bidirectional |
| 24 | IO24/P0.30 | bidirectional |
| 25 | IO25/P0.04 | bidirectional |
| 26 | GND | power_in |
| 27 | IO27/P0.05 | bidirectional |
| 28 | NFC1/IO28/P0.09 | bidirectional |
| 29 | NFC2/IO29/P0.10 | bidirectional |
| 30 | GND | power_in |
| 31 | VBUS | power_in |
| 32 | TRACE_D2/IO32/P0.11 | bidirectional |
| 33 | TRACE_D3/IO33/P1.09 | bidirectional |
| 34 | IO34/P1.08 | bidirectional |
| 35 | IO35/P1.01 | bidirectional |
| 36 | IO36/P1.02 | bidirectional |
| 37 | IO37/P1.03 | bidirectional |
| 38 | IO38/P1.10 | bidirectional |
| 39 | IO39/P1.11 | bidirectional |
| 40 | IO40/P1.15 | bidirectional |
| 41 | IO41/P1.14 | bidirectional |
| 42 | IO42/P0.26 | bidirectional |
| 43 | IO43/P0.06 | bidirectional |
| 44 | IO44/P0.27 | bidirectional |
| 45 | TRACE_CLK/IO45/P0.07 | bidirectional |
| 46 | TRACE_D1/IO46/P0.12 | bidirectional |
| 47 | QSPI_D3/IO47/P0.23 | bidirectional |
| 48 | QSPI_D1/IO48/P0.21 | bidirectional |
| 49 | QSPI_D2/IO49/P0.22 | bidirectional |
| 50 | QSPI_D0/IO50/P0.20 | bidirectional |
| 51 | QSPI_CS/IO51/P0.17 | bidirectional |
| 52 | QSPI_CLK/IO52/P0.19 | bidirectional |
| 53 | GND | power_in |
| 54 | USB_DP | bidirectional |
| 55 | USB_DM | bidirectional |
| 56 | EGP | power_in |
| 57 | EGP | power_in |
| 58 | EGP | power_in |
| 59 | EGP | power_in |
| 60 | EGP | power_in |
| 61 | EGP | power_in |
| 62 | EGP | power_in |
| 63 | EGP | power_in |
| 64 | EGP | power_in |
| 65 | EGP | power_in |
| 66 | EGP | power_in |
| 67 | EGP | power_in |
| 68 | EAGP | power_in |
| 69 | EAGP | power_in |
| 70 | EAGP | power_in |
| 71 | EAGP | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-thing-plus-nina-b306.html)



u-blox UBX-17052099 R11 pp. 2, 6&#x2013;9, 24&#x2013;26, 29&#x2013;30, 43&#x2013;44, 49&#x2013;51. UBX-17056748 R13 pp. 38&#x2013;39, 42 saved as evidence/859/integration.pdf. SparkFun Thing Plus WRL-20854 hookup guide photo.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 4 | `nrf52840` |
| 14 | `u_blox` |
| 15 | `nina_b306_00b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf52840/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).