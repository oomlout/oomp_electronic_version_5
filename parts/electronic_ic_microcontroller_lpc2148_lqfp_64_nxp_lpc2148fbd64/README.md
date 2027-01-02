# NXP LPC2148FBD64 ARM7TDMI-S microcontroller, 512 kB flash, LQFP-64

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/lpc2148/lqfp_64/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9RBI0O`** or the three words **wheel thank crisp**.






## Drawing and model handoff

- **assembly** — Verify board revision, physical marking and firmware memory map before assembly. Confirm USB D+/D&#x2212; and VBUS routing, P0.14 boot strap, crystal, RTC and actual VCC. KiCad RTXC1/2 on pins 3 and 5 map to NXP RTCX1/2. Do not treat LPC2138 as USB-equivalent.
- **board evidence** — SparkFun Logomatic U4. Official Logomatic hookup guide pin table identifies LPC2148 and links the NXP sheet. USB P-D+ and P-D&#x2212; on 10/11 and UART/SPI pin assignments match Fig. 4. Original LPC213X schematic labels 10/11 as GPIO. Firmware/Main/Makefile also says LPC2138 despite the USB requirement. Treat LPC2148 as a guide-backed candidate.
- **dimensions** — SOT314-2. 10.0 &#x00B1;0.1 mm body, 12.0 &#x00B1;0.15 mm span and 1.6 mm maximum height. Sixteen 0.17&#x2013;0.27 mm leads per side on 0.50 pitch.
- **land pattern** — Stock LQFP-64 at 0.5 pitch with 1.55 &#x00D7; 0.30 mm leads on 11.35 mm centres. Original SQFP-S-10X10-64 uses 1.60 &#x00D7; 0.30 lands at 11.2 mm centres.
- **marking** — Pin 1 index per Fig. 15 only. The package drawing gives no fixed production text.
- **model reference** — KiCad LQFP-64_10x10mm_P0.5mm. Nominal display shape with schematic mould details. Typography and placement illustrative.
- **orientation** — Fig. 4 pin 1 upper left in KiCad view. Fig. 15 mechanical drawing needs 90&#x00B0; clockwise rotation. Pins 10 and 11 are USB D+ and D&#x2212;. RTXC1/2 on 3/5, main clock on 61/62.
- **package reference** — NXP LPC2141/42/44/46/48 Rev. 5, 12 August 2011. Type and memory p. 2, Fig. 4 and pin functions pp. 6&#x2013;12, supply p. 27, Fig. 15 SOT314-2 p. 40.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_microcontroller_lpc2148_lqfp_64_nxp_lpc2148fbd64` |
| Type | IC |
| Package / style | lqfp 64 |
| Outline | 12.00 &#x00B1;0.15 &#x00D7; 12.00 &#x00B1;0.15 mm |
| Documented pins | 64 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 60 MHz maximum |
| Flash | 512 kB |
| Interface | Full-speed USB device, two UARTs, SPI, SSP and two I&#x00B2;C buses |
| Sram | 32 kB plus 8 kB shared with USB DMA |
| Supply voltage | 3.0 to 3.6 V |





## Engineering drawings


[![NXP LPC2148FBD64 ARM7TDMI-S microcontroller, 512 kB flash, LQFP-64 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 10.0 mm |
| Body Width | 10.0 mm |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 12.0 mm |
| Maximum Height | 1.6 mm |
| Overall Width Across Leads | 12.0 mm |
| Width | 12.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LPC2148FBD64` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P0.21 | bidirectional |
| 2 | P0.22 | bidirectional |
| 3 | RTXC1 | input |
| 4 | P1.19 | bidirectional |
| 5 | RTXC2 | output |
| 6 | VSS | power_in |
| 7 | VDDA | power_in |
| 8 | P1.18 | bidirectional |
| 9 | P0.25 | bidirectional |
| 10 | D+ | bidirectional |
| 11 | D- | bidirectional |
| 12 | P1.17 | bidirectional |
| 13 | P0.28 | bidirectional |
| 14 | P0.29 | bidirectional |
| 15 | P0.30 | bidirectional |
| 16 | P1.16 | bidirectional |
| 17 | P0.31/UP_LED/CONNECT | output |
| 18 | VSS | power_in |
| 19 | P0.0/TXD0 | bidirectional |
| 20 | P1.31 | bidirectional |
| 21 | P0.1/RXD0 | bidirectional |
| 22 | P0.2/SCL0 | bidirectional |
| 23 | VDD | power_in |
| 24 | P1.26 | bidirectional |
| 25 | VSS | power_in |
| 26 | P0.3/SDA0 | bidirectional |
| 27 | P0.4/SCK0 | bidirectional |
| 28 | P1.25 | bidirectional |
| 29 | P0.5/MISO0 | bidirectional |
| 30 | P0.6/MOSI0 | bidirectional |
| 31 | P0.7/SSEL0 | bidirectional |
| 32 | P1.24 | bidirectional |
| 33 | P0.8/TXD1 | bidirectional |
| 34 | P0.9/RXD1 | bidirectional |
| 35 | P0.10 | bidirectional |
| 36 | P1.23 | bidirectional |
| 37 | P0.11 | bidirectional |
| 38 | P0.12 | bidirectional |
| 39 | P0.13 | bidirectional |
| 40 | P1.22 | bidirectional |
| 41 | P0.14 | bidirectional |
| 42 | VSS | power_in |
| 43 | VDD | power_in |
| 44 | P1.21 | bidirectional |
| 45 | P0.15 | bidirectional |
| 46 | P0.16 | bidirectional |
| 47 | P0.17/SCK1 | bidirectional |
| 48 | P1.20 | bidirectional |
| 49 | VBAT | power_in |
| 50 | VSS | power_in |
| 51 | VDD | power_in |
| 52 | P1.30 | bidirectional |
| 53 | P0.18/MISO1 | bidirectional |
| 54 | P0.19/MOSI1 | bidirectional |
| 55 | P0.20/SSEL1 | bidirectional |
| 56 | P1.29 | bidirectional |
| 57 | ~{RESET} | input |
| 58 | P0.23/VBUS | bidirectional |
| 59 | VSSA | power_in |
| 60 | P1.28 | bidirectional |
| 61 | XTAL2 | output |
| 62 | XTAL1 | input |
| 63 | VREF | input |
| 64 | P1.27 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/logomatic-hookup-guide/all)



NXP LPC2141/42/44/46/48 Rev. 5, 12 August 2011. Type and memory p. 2, Fig. 4 and pin functions pp. 6&#x2013;12, supply p. 27, Fig. 15 SOT314-2 p. 40.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_lpc2148_lqfp_64_nxp_lpc2148fbd64)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `lpc2148` |
| 5 | `lqfp_64` |
| 14 | `nxp` |
| 15 | `lpc2148fbd64` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_lpc2148_lqfp_64_nxp_lpc2148fbd64.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_lpc2148_lqfp_64_nxp_lpc2148fbd64.kicad_mod) |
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
| **Lqfp-64 10x10mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/LQFP-64_10x10mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_lpc2148_lqfp_64_nxp_lpc2148fbd64)



[Browse this category](../../navigation/electronic/ic/microcontroller/lpc2148/lqfp_64/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).