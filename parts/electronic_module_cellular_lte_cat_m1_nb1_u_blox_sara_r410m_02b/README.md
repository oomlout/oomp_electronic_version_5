# u-blox SARA-R410M-02B LTE Cat M1 and NB1 cellular modem, LGA-96

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/cellular/lte_cat_m1_nb1/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6BAJQJ`** or the three words **peace license life**.






## Drawing and model handoff

- **assembly** — Verify UBX-16029218, paste and H2 fit, RF isolation including bottom 2.4 x 1.2 keepout at (-12,-3.3), 50 ohm antenna, supply droop, USB differential pair and module revision. RTS/CTS flow control unsupported per R11.
- **board evidence** — U6 value SARA-R410M-2B resolved by SparkFun guide. 33 grounded explicitly permitted p. 18. 2, 31, I2S and SDIO open. 12 TXD input RX-CELL, 13 RXD output TX-CELL. USB, SIM, GPIO, UART, I2C, 1.8 V and 3.3 V nets consistent. ANT to C15, ANT_DET to R8. All central grounds connected.
- **dimensions** — Fig. 3. 26 &#x00B1;0.2 x 16 &#x00B1;0.2 x 2.53 +0.25/-0.15 mm. H2=0.90 on grounds adjacent to antenna, other lateral widths 0.80.
- **land pattern** — SparkFun EAGLE SARA-LGA. All 96 centres and stencil openings checked. Outer lands 1.5 x 0.8, including 55 and 57 narrower than H2. Paste 1.55 x 0.75 shifted outward 0.05, centre 1.05 square on 1.1. Board RF exclusions not embedded.
- **marking** — Model: SARA-R410M per https://cdn.sparkfun.com/assets/learn_tutorials/8/1/6/hardware-power-02.jpg and Fig. 6 format. Omit lot, type extension, codes, IMEI and approvals.
- **model reference** — Figures 3 and 6. White label on shield with black dot. Carrier, shield details and label size approximate. H2 edges inferred from J2.
- **orientation** — Fig. 2 rotated CCW 90 degrees. Label upright with pin 1 lower left. Figure 3 underside reflected. Board element rotated 180 degrees.
- **package reference** — SARA 96 LGA. Original R11 for shield. Verify exact production revision and band approvals before sourcing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b` |
| Type | Module |
| Package / style | cellular |
| Outline | 26.0 &#x00D7; 16.0 mm |
| Documented pins | 96 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bands | LTE 2, 3, 4, 5, 8, 12, 13, 20, 28 per R11 |
| Interfaces | UART, USB, SIM, I2C, external 50 ohm antenna |
| Logic | V_INT 1.8 V output |
| Supply | 3.2 to 4.2 V normal, 3.8 V nominal |
| Temperature | -20 to +65 C normal, -40 to +85 C extended |





## Engineering drawings


[![u-blox SARA-R410M-02B LTE Cat M1 and NB1 cellular modem, LGA-96 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Central Pitch | 2.1 mm |
| Height | 2.53 mm |
| Lead Pitch | 1.1 mm |
| Length | 26.0 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SARA-R410M-02B` |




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
| 19 | GPIO6 | bidirectional |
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
| 33 | RSVD | passive |
| 34 | I2S_WA/SPI_MOSI | no_connect |
| 35 | I2S_TXD/SPI_CS | no_connect |
| 36 | I2S_CLK/SPI_CLK | no_connect |
| 37 | I2S_RXD/SPI_MISO | no_connect |
| 38 | SIM_CLK | output |
| 39 | SIM_IO | bidirectional |
| 40 | SIM_RST | output |
| 41 | VSIM | power_out |
| 42 | GPIO5 | bidirectional |
| 43 | GND | power_in |
| 44 | SDIO_D2 | no_connect |
| 45 | SDIO_CLK | no_connect |
| 46 | SDIO_CMD | no_connect |
| 47 | SDIO_D0 | no_connect |
| 48 | SDIO_D3 | no_connect |
| 49 | SDIO_D1 | no_connect |
| 50 | GND | power_in |
| 51 | VCC | power_in |
| 52 | VCC | power_in |
| 53 | VCC | power_in |
| 54 | GND | power_in |
| 55 | GND | power_in |
| 56 | ANT | passive |
| 57 | GND | power_in |
| 58 | GND | power_in |
| 59 | GND | power_in |
| 60 | GND | power_in |
| 61 | GND | power_in |
| 62 | ANT_DET | input |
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




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/lte-cat-m1nb-iot-shield-hookup-guide/all?print=1)



u-blox UBX-16024152 R11 pp. 2, 16&#x2013;19, 21&#x2013;22, 29, 34&#x2013;35. SparkFun shield guide names -02B, 250 per reel per u-blox. Do not infer -00 hardware version or firmware.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `cellular` |
| 4 | `lte_cat_m1_nb1` |
| 14 | `u_blox` |
| 15 | `sara_r410m_02b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_cellular_lte_cat_m1_nb1_u_blox_sara_r410m_02b)



[Browse this category](../../navigation/electronic/module/cellular/lte_cat_m1_nb1/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).