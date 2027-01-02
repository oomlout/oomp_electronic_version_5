# Microchip PIC16F913-I/SO LCD microcontroller, wide SOIC-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/soic_28_wide/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4H9YZN`** or the three words **index magic seek**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check exact device memory, firmware, oscillator configuration and programming voltage.
- **board evidence** — U2 on sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate. PIC16F913 SO-28W at 1.27 pitch. Programming on 1/27/28, grounds 8/19, 5 V at 20, RC6/TX 17 to RX and RC7/RX 18 to TX. Check multiplexed functions against datasheet.
- **dimensions** — Wide SOIC 17.90 by 7.50 mm, 10.30 span, maximum 2.65 height. Scale KiCad native height to drawing maximum. Ink position illustrative.
- **land pattern** — 1.27 pitch wide SOIC. Confirm pad overlap on original 9.906 row centres.
- **marking** — PDF p. 308 gives PIC16F913 and -I/SO on 28-lead SOIC. Omit production codes, packaging indicator and logo.
- **model reference** — Wide SOIC 17.90 by 7.50 mm, 10.30 span, maximum 2.65 height. Scale KiCad native height to drawing maximum. Ink position illustrative.
- **orientation** — RE3/MCLR pin 1 by index. Counterclockwise top view. ICSPCLK/DAT at 27/28.
- **package reference** — SOIC 28 WIDE


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic16f913_i_so` |
| Type | IC |
| Package / style | soic 28 wide |
| Outline | 17.9 &#x00D7; 7.5 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 20 MHz requires 4.5 V minimum, 10 MHz requires 3 V. At 2 V use up to 4 MHz or 8 MHz for HFINTOSC/EC per DS41250F p. 257. |
| Interfaces | LCD drive, AUSART, SSP and ICSP |
| Supply voltage | 2.0 to 5.5 V, observe frequency limits |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Microchip PIC16F913-I/SO LCD microcontroller, wide SOIC-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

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
| Manufacturer part number | `PIC16F913-I/SO` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RE3/~{MCLR}/VPP | input |
| 2 | RA0/AN0/C1-/SEG12 | bidirectional |
| 3 | RA1/AN1/C2-/SEG7 | bidirectional |
| 4 | RA2/AN2/C2+/VREF-/COM2 | bidirectional |
| 5 | RA3/AN3/C1+/VREF+/COM3/SEG15 | bidirectional |
| 6 | RA4/C1OUT/T0CKI/SEG4 | bidirectional |
| 7 | RA5/AN4/C2OUT/~{SS}/SEG5 | bidirectional |
| 8 | VSS | power_in |
| 9 | RA7/OSC1/CLKIN/T1OSI | bidirectional |
| 10 | RA6/OSC2/CLKOUT/T1OSO | bidirectional |
| 11 | RC0/VLCD1 | bidirectional |
| 12 | RC1/VLCD2 | bidirectional |
| 13 | RC2/VLCD3 | bidirectional |
| 14 | RC3/SEG6 | bidirectional |
| 15 | RC4/T1G/SDO/SEG11 | bidirectional |
| 16 | RC5/T1CKI/CCP1/SEG10 | bidirectional |
| 17 | RC6/TX/CK/SCK/SCL/SEG9 | bidirectional |
| 18 | RC7/RX/DT/SDI/SDA/SEG8 | bidirectional |
| 19 | VSS | power_in |
| 20 | VDD | power_in |
| 21 | RB0/INT/SEG0 | bidirectional |
| 22 | RB1/SEG1 | bidirectional |
| 23 | RB2/SEG2 | bidirectional |
| 24 | RB3/SEG3 | bidirectional |
| 25 | RB4/COM0 | bidirectional |
| 26 | RB5/COM1 | bidirectional |
| 27 | RB6/ICSPCLK/ICDCK/SEG14 | bidirectional |
| 28 | RB7/ICSPDAT/ICDDAT/SEG13 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/microchip-technology/PIC16F913-I-SO/857571)



Microchip DS41250F pp. 1, 4&#x2013;5, 306, 311 and 327 (PDF pp. 3, 6&#x2013;7, 308, 313 and 329).





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic16f913_i_so)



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
| 15 | `pic16f913_i_so` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic16f913_i_so.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic16f913_i_so.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_pic_soic_28_wide_microchip_pic16f913_i_so)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_pic/soic_28_wide/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).