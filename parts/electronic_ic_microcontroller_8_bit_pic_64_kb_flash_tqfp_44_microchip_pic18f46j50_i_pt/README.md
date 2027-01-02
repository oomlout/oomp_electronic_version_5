# Microchip PIC18F46J50-I/PT 8-bit USB PIC microcontroller with 64 KB flash, TQFP-44

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic_64_kb_flash/tqfp_44/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`84YW2N`** or the three words **spatial minimum mass**.






## Drawing and model handoff

- **assembly** — Check VCAP capacitor and core regulator, USB rail, ICSP, clock configuration and PPS. Leave NC open. Verify internal oscillator selection before using RA7/RA6 as GPIO.
- **board evidence** — IC3 exact MPN, all 44 primary pin assignments match. Use p. 7 for alternate functions, especially 14 KBI0 and 24 RCV. 12/13/33/34 open, 18 MCLR, 23 C13 10 uF, 30/31 PRG_SW/MS3, 37 3V3, 42/43 USB D-/D+.
- **dimensions** — C04-076B 10 mm square body and 12 mm span. Nominal body 1.0 plus 0.10 standoff. 1.20 maximum height.
- **land pattern** — 0.8 pitch no EP. C04-2076A 1.50 &#x00D7; 0.55 at 11.40 row centres. KiCad 1.475 &#x00D7; 0.55 at 11.325. EiBotBoard 1.50 &#x00D7; 0.50 at 11.6.
- **marking** — P. 532 TQFP example shows 18F46J50 above -I/PT. Omit logo, compliance mark and variable production row.
- **model reference** — KiCad TQFP-44 at 1.10 height. Generic index and lead details. Print position approximate.
- **orientation** — Top 1 RC7 upper left, anticlockwise. Pin index below left when reading legend.
- **package reference** — PT 44-lead thin QFP, industrial. Exclude ML QFN, LF and 28-pin parts.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_pic_64_kb_flash_tqfp_44_microchip_pic18f46j50_i_pt` |
| Type | IC |
| Package / style | tqfp 44 |
| Outline | 12.0 &#x00D7; 12.0 mm |
| Documented pins | 44 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | Up to 48 MHz |
| Memory | 64 KB flash, 3.8 KB data RAM |
| Supply | 2.15 to 3.6 V with internal regulator, verify USB limits separately |
| Temperature | Industrial -40 to +85 C |





## Engineering drawings


[![Microchip PIC18F46J50-I/PT 8-bit USB PIC microcontroller with 64 KB flash, TQFP-44 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Side | 10.0 mm |
| Height | 1.1 mm |
| Lead Pitch | 0.8 mm |
| Length | 12.0 mm |
| Maximum Height | 1.2 mm |
| Width | 12.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC18F46J50-I/PT` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RC7/RP18 | bidirectional |
| 2 | RD4/RP21 | bidirectional |
| 3 | RD5/RP22 | bidirectional |
| 4 | RD6/RP23 | bidirectional |
| 5 | RD7/RP24 | bidirectional |
| 6 | VSS | power_in |
| 7 | VDD | power_in |
| 8 | RB0/RP3 | bidirectional |
| 9 | RB1/RP4 | bidirectional |
| 10 | RB2/RP5 | bidirectional |
| 11 | RB3/RP6 | bidirectional |
| 12 | NC | no_connect |
| 13 | NC | no_connect |
| 14 | RB4/RP7 | bidirectional |
| 15 | RB5/RP8 | bidirectional |
| 16 | RB6/PGC/RP9 | bidirectional |
| 17 | RB7/PGD/RP10 | bidirectional |
| 18 | ~{MCLR} | input |
| 19 | RA0/RP0 | bidirectional |
| 20 | RA1/RP1 | bidirectional |
| 21 | RA2 | bidirectional |
| 22 | RA3 | bidirectional |
| 23 | VDDCORE/VCAP | passive |
| 24 | RA5/RP2 | bidirectional |
| 25 | RE0 | bidirectional |
| 26 | RE1 | bidirectional |
| 27 | RE2 | bidirectional |
| 28 | VDD | power_in |
| 29 | VSS | power_in |
| 30 | RA7/OSC1 | bidirectional |
| 31 | RA6/OSC2 | bidirectional |
| 32 | RC0/RP11 | bidirectional |
| 33 | NC | no_connect |
| 34 | NC | no_connect |
| 35 | RC1/RP12 | bidirectional |
| 36 | RC2/RP13 | bidirectional |
| 37 | VUSB | power_in |
| 38 | RD0 | bidirectional |
| 39 | RD1 | bidirectional |
| 40 | RD2/RP19 | bidirectional |
| 41 | RD3/RP20 | bidirectional |
| 42 | RC4/D- | bidirectional |
| 43 | RC5/D+ | bidirectional |
| 44 | RC6/RP17 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/PIC18F46J50)



Microchip PIC18F46J50 DS39931D pp. 7, 13, 429, 532, 542&#x2013;543 and 561. SparkFun WIG-10025 https://cdn.sparkfun.com//assets/parts/4/2/0/5/10025-01.jpg saved at queue/301_600/evidence/504/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_pic_64_kb_flash_tqfp_44_microchip_pic18f46j50_i_pt)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_pic_64_kb_flash` |
| 5 | `tqfp_44` |
| 14 | `microchip` |
| 15 | `pic18f46j50_i_pt` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_pic_64_kb_flash_tqfp_44_microchip_pic18f46j50_i_pt.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_pic_64_kb_flash_tqfp_44_microchip_pic18f46j50_i_pt.kicad_mod) |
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
| **Tqfp-44 10x10mm p0.8mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/TQFP-44_10x10mm_P0.8mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_pic_64_kb_flash_tqfp_44_microchip_pic18f46j50_i_pt)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic_64_kb_flash/tqfp_44/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).