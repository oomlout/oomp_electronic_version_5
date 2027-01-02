# Microchip PIC16F88-I/SS 8-bit PIC microcontroller, SSOP-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/ssop_20/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`80TRWT`** or the three words **snow vote crew**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check ICSP voltage, clock, code, dual supply pairs and actual row overlap.
- **board evidence** — IC1 on sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack. PIC16F88-SSOP, 20 lands on 0.65 pitch and 7.25 row centres. MCLR 4, VSS 5/6, VDD 15/16, serial RX 9, ICSP 13/14, oscillator 17/18. Reject smaller 18-pin SOIC or DIP.
- **dimensions** — KiCad SSOP-20 with 7.8 mm span and 7.2 mm length. Scale native height 2.10 to 2.00 mm maximum of the drawing. Ink positioning is illustrative.
- **land pattern** — Use 0.65 pitch SSOP-20, body 5.30 by 7.20 and lead span 7.80 mm. Check overlap with legacy 7.25 rows.
- **marking** — P. 205 shows PIC16F88 and -I/SS with pin one lower left. Omit date and lot fields, logo and packaging indicator.
- **model reference** — KiCad SSOP-20 with 7.8 mm span and 7.2 mm length. Scale native height 2.10 to 2.00 mm maximum of the drawing. Ink positioning is illustrative.
- **orientation** — Top view counterclockwise from RA2. Pair supply pins on each side and observe the alternate CCP1 routing.
- **package reference** — SSOP 20


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_pic_ssop_20_microchip_pic16f88_i_ss` |
| Type | IC |
| Package / style | ssop 20 |
| Outline | 7.2 &#x00D7; 5.3 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Ccp1 | CCPMX selects RB0 or RB3 |
| Clock | 20 MHz maximum HS oscillator |
| Supply voltage | 4.0 to 5.5 V |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Microchip PIC16F88-I/SS 8-bit PIC microcontroller, SSOP-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.0 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.2 mm |
| Maximum Height | 2.0 mm |
| Overall Width Across Leads | 7.8 mm |
| Width | 5.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC16F88-I/SS` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RA2/AN2/CVREF/VREF- | bidirectional |
| 2 | RA3/AN3/VREF+/C1OUT | bidirectional |
| 3 | RA4/AN4/T0CKI/C2OUT | bidirectional |
| 4 | RA5/~{MCLR}/VPP | input |
| 5 | VSS | power_in |
| 6 | VSS | power_in |
| 7 | RB0/INT/CCP1 | bidirectional |
| 8 | RB1/SDI/SDA | bidirectional |
| 9 | RB2/SDO/RX/DT | bidirectional |
| 10 | RB3/PGM/CCP1 | bidirectional |
| 11 | RB4/SCK/SCL | bidirectional |
| 12 | RB5/~{SS}/TX/CK | bidirectional |
| 13 | RB6/AN5/PGC/T1OSO/T1CKI | bidirectional |
| 14 | RB7/AN6/PGD/T1OSI | bidirectional |
| 15 | VDD | power_in |
| 16 | VDD | power_in |
| 17 | RA6/OSC2/CLKO | bidirectional |
| 18 | RA7/OSC1/CLKI | bidirectional |
| 19 | RA0/AN0 | bidirectional |
| 20 | RA1/AN1 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/microchip-technology/PIC16F88-I-SS/529782)



Microchip DS30487D pp. 2, 163, 177, 205, 210 and 227. Industrial SSOP-20.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_pic_ssop_20_microchip_pic16f88_i_ss)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_pic` |
| 5 | `ssop_20` |
| 14 | `microchip` |
| 15 | `pic16f88_i_ss` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_pic_ssop_20_microchip_pic16f88_i_ss.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_pic_ssop_20_microchip_pic16f88_i_ss.kicad_mod) |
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
| **Ssop-20 5.3x7.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-20_5.3x7.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_pic_ssop_20_microchip_pic16f88_i_ss)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/ssop_20/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).