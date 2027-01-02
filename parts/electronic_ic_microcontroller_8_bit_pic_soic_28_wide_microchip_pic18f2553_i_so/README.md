# Microchip PIC18F2553-I/SO USB PIC18 microcontroller with 12-bit ADC SOIC-28 wide

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/soic_28_wide/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5ZE8PQ`** or the three words **off salute foot**.






## Drawing and model handoff

- **assembly** — Verify silicon, USB firmware, VREGEN and C1 before assembly. DS39632E p. 170 requires 220 nF &#x00B1;20% on VUSB with regulator enabled. Host shows 100 nF only. Do not assume 2455 firmware or ADC setup.
- **board evidence** — SparkFun U2 pins correspond by net. RA4 on pin 6 has no AN4 despite symbol. AN4 is RA5. Q1 24 MHz, RC0&#x2013;2 SL1/SL2/CS1, VUSB C1, 15/16 D&#x2212;/D+, 17/18 TX/RX, VSS 8/19, USB VBUS 20, RB0&#x2013;5 and ICSP 1/27/28. Verify actual assembly.
- **dimensions** — Microchip 28 SO, 17.90 &#x00D7; 7.50 body, 10.30 lead envelope. Height 2.65 maximum.
- **land pattern** — Microchip C04-2052A 2.00 &#x00D7; 0.60 at 9.40 centres. KiCad 2.05 &#x00D7; 0.60 at 9.30. U2 rotated 90&#x00B0; clockwise with 1.524 &#x00D7; 0.762 at +4.953 and &#x2212;4.826. Review heel and toe.
- **marking** — SparkFun DEV-00762 photo clearly shows PIC18F2553-I/SO in one line. DS39887C p. 45 decodes suffix. Omit e3, logo and trace code.
- **model reference** — KiCad 28W 17.9 with Z scaled from 2.75 to maximum 2.65. Dimple and font illustrative.
- **orientation** — Pin 1 at upper left in vertical view, lower left with marking upright. See 00762-01.
- **package reference** — Select industrial SO per DEV-00762 photo and README. Order without T selected. Exclude PIC18F2455 with 24 KiB and 10-bit ADC despite library name.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic18f2553_i_so` |
| Type | IC |
| Package / style | soic 28 wide |
| Outline | 17.9 &#x00D7; 7.5 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adc | 12-bit |
| Clock | Up to 48 MHz |
| Flash | 32768 bytes |
| Ram | 2048 bytes |
| Supply | 4.2&#x2013;5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip PIC18F2553-I/SO USB PIC18 microcontroller with 12-bit ADC SOIC-28 wide A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.65 mm |
| Lead Pitch | 1.27 mm |
| Length | 17.9 mm |
| Maximum Height | 2.65 mm |
| Overall Width Across Leads | 10.3 mm |
| Width | 7.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC18F2553-I/SO` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{MCLR}/VPP/RE3 | input |
| 2 | RA0/AN0 | bidirectional |
| 3 | RA1/AN1 | bidirectional |
| 4 | RA2/AN2/VREF-/CVREF | bidirectional |
| 5 | RA3/AN3/VREF+ | bidirectional |
| 6 | RA4/T0CKI/C1OUT/RCV | bidirectional |
| 7 | RA5/AN4/~{SS}/HLVDIN/C2OUT | bidirectional |
| 8 | VSS | power_in |
| 9 | OSC1/CLKI | input |
| 10 | OSC2/CLKO/RA6 | bidirectional |
| 11 | RC0/T1OSO/T13CKI | bidirectional |
| 12 | RC1/T1OSI/CCP2/UOE | bidirectional |
| 13 | RC2/CCP1 | bidirectional |
| 14 | VUSB | passive |
| 15 | RC4/D-/VM | bidirectional |
| 16 | RC5/D+/VP | bidirectional |
| 17 | RC6/TX/CK | bidirectional |
| 18 | RC7/RX/DT/SDO | bidirectional |
| 19 | VSS | power_in |
| 20 | VDD | power_in |
| 21 | RB0/AN12/INT0/FLT0/SDI/SDA | bidirectional |
| 22 | RB1/AN10/INT1/SCK/SCL | bidirectional |
| 23 | RB2/AN8/INT2/VMO | bidirectional |
| 24 | RB3/AN9/CCP2/VPO | bidirectional |
| 25 | RB4/AN11/KBI0 | bidirectional |
| 26 | RB5/KBI1/PGM | bidirectional |
| 27 | RB6/KBI2/PGC | bidirectional |
| 28 | RB7/KBI3/PGD | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/PIC18F2553)



Microchip DS39887C pp. 4, 7&#x2013;8, 37, 45. In queue/301_600/evidence/534/ see family.pdf DS39632E &#x00A7;17.2.2.8, package.pdf C04-052C pp. 1&#x2013;3 and photo.jpg SparkFun DEV-00762.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic18f2553_i_so)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_pic` |
| 5 | `soic_28_wide` |
| 14 | `microchip` |
| 15 | `pic18f2553_i_so` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic18f2553_i_so.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic18f2553_i_so.kicad_mod) |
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
| **Soic-28w 7.5x17.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-28W_7.5x17.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic18f2553_i_so)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/soic_28_wide/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).