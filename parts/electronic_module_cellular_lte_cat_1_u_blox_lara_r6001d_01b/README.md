# u-blox LARA-R6001D-01B global LTE Cat 1 data-only modem with 3G and 2G fallback, LGA-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/cellular/lte_cat_1/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2UKG0P`** or the three words **empower chimney casino**.






## Drawing and model handoff

- **assembly** — 3.3V_SW2 sits at normal supply minimum. Verify burst droop, V_INT loading, flow control, RF keepouts on both antennas and 50 ohm routing per UBX-21010011. Provide diagnostic test access to 33. Check stencil and revision.
- **board evidence** — RTK EVK U8 IC-16661 DTR/RTS tied low. USB 28/29 through R9/R10, TXD input 12, RXD output 13, SIM 38&#x2013;41, primary 56 C82, diversity 62 C83, V_INT to VCCIO, GPIO1 NI, 59 and 97&#x2013;100 open. All 65&#x2013;96 grounded. No diagnostic point on 33.
- **dimensions** — Fig. 6. 26 &#x00B1;0.2 x 24 &#x00B1;0.2 x 2.6 +0.27/-0.17 mm. Outer lands on 1.10 pitch, central lands 1.1 square.
- **land pattern** — SparkFun LARA-LGA 100 pads. Perimeter paste 1.55 x 0.75 displaced 0.05 outward, inner 1.05 square except 97&#x2013;100 trimmed 0.05 on inner X edge. RF exclusions require manual layout.
- **marking** — LARA-R6001D per Fig. 9 format and SparkFun 21284 MIKROE 4G LTE 2 Click Data photo. Photo shows earlier 00B-00, use only common product name. Omit revision, logo, IMEI, production and regulatory codes.
- **model reference** — Figs. 6 and 9. Pin dot and label per Click photo, shield, label dimensions, plating and carrier thickness illustrative.
- **orientation** — Fig. 6 underside reflected vertically. Pin 1 lower left on label side. EVK rotates U8 270 degrees.
- **package reference** — LARA LGA-100 data-only maintenance release. RFCTRL1/2 present, unlike -00B.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b` |
| Type | Module |
| Package / style | cellular |
| Outline | 26.0 &#x00D7; 24.0 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interfaces | UART, USB, SIM, I2C, two external 50 ohm antennas |
| Logic | V_INT 1.8 V output, 70 mA maximum |
| Supply | 3.3 to 4.5 V normal, 3.8 V typical |
| Temperature | -20 to +65 C normal, -40 to +85 C extended |





## Engineering drawings


[![u-blox LARA-R6001D-01B global LTE Cat 1 data-only modem with 3G and 2G fallback, LGA-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Central Pitch | 2.1 mm |
| Height | 2.6 mm |
| Lead Pitch | 1.1 mm |
| Length | 26.0 mm |
| Width | 24.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LARA-R6001D-01B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RSVD | no_connect |
| 3 | GND | power_in |
| 4 | V_INT | power_out |
| 5 | GND | power_in |
| 6 | DSR | output |
| 7 | RI | output |
| 8 | DCD | output |
| 9 | DTR | input |
| 10 | RTS | input |
| 11 | CTS | output |
| 12 | TXD | input |
| 13 | RXD | output |
| 14 | GND | power_in |
| 15 | PWR_ON | input |
| 16 | GPIO1 | bidirectional |
| 17 | VUSB_DET | input |
| 18 | RESET_N | input |
| 19 | GPIO6 | output |
| 20 | GND | power_in |
| 21 | GND | power_in |
| 22 | GND | power_in |
| 23 | GPIO2 | bidirectional |
| 24 | GPIO3 | bidirectional |
| 25 | GPIO4 | bidirectional |
| 26 | SDA | bidirectional |
| 27 | SCL | open_collector |
| 28 | USB_D- | bidirectional |
| 29 | USB_D+ | bidirectional |
| 30 | GND | power_in |
| 31 | RSVD | no_connect |
| 32 | GND | power_in |
| 33 | RSVD_DIAG | passive |
| 34 | I2S_WA | bidirectional |
| 35 | I2S_TXD | bidirectional |
| 36 | I2S_CLK | bidirectional |
| 37 | I2S_RXD | bidirectional |
| 38 | SIM_CLK | output |
| 39 | SIM_IO | bidirectional |
| 40 | SIM_RST | output |
| 41 | VSIM | power_out |
| 42 | GPIO5 | bidirectional |
| 43 | GND | power_in |
| 44 | RSVD | no_connect |
| 45 | RSVD | no_connect |
| 46 | RSVD | no_connect |
| 47 | RSVD | no_connect |
| 48 | RSVD | no_connect |
| 49 | RSVD | no_connect |
| 50 | GND | power_in |
| 51 | VCC | power_in |
| 52 | VCC | power_in |
| 53 | VCC | power_in |
| 54 | GND | power_in |
| 55 | GND | power_in |
| 56 | ANT1 | passive |
| 57 | GND | power_in |
| 58 | GND | power_in |
| 59 | ANT_DET | input |
| 60 | GND | power_in |
| 61 | GND | power_in |
| 62 | ANT2 | input |
| 63 | GND | power_in |
| 64 | GND | power_in |
| 65 | GND | power_in |
| 66 | GND | power_in |
| 67 | GND | power_in |
| 68 | GND | power_in |
| 69 | GND | power_in |
| 70 | GND | power_in |
| 71 | GND | power_in |
| 72 | GND | power_in |
| 73 | GND | power_in |
| 74 | GND | power_in |
| 75 | GND | power_in |
| 76 | GND | power_in |
| 77 | GND | power_in |
| 78 | GND | power_in |
| 79 | GND | power_in |
| 80 | GND | power_in |
| 81 | GND | power_in |
| 82 | GND | power_in |
| 83 | GND | power_in |
| 84 | GND | power_in |
| 85 | GND | power_in |
| 86 | GND | power_in |
| 87 | GND | power_in |
| 88 | GND | power_in |
| 89 | GND | power_in |
| 90 | GND | power_in |
| 91 | GND | power_in |
| 92 | GND | power_in |
| 93 | GND | power_in |
| 94 | GND | power_in |
| 95 | GND | power_in |
| 96 | GND | power_in |
| 97 | RFCTRL1 | output |
| 98 | RFCTRL2 | output |
| 99 | RSVD | no_connect |
| 100 | RSVD | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://docs.sparkfun.com/SparkFun_RTK_EVK/resources/)



u-blox UBX-21004391 R10 pp. 2, 18&#x2013;21, 23, 33, 37&#x2013;38. SparkFun RTK EVK Resources specifies LARA-R6001D-01B-00. Table 39 ordering number ends -01B, 150/reel.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `cellular` |
| 4 | `lte_cat_1` |
| 14 | `u_blox` |
| 15 | `lara_r6001d_01b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b)



[Browse this category](../../navigation/electronic/module/cellular/lte_cat_1/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).