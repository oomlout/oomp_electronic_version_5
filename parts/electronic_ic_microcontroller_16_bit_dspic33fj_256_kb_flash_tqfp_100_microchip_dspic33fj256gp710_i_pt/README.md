# Microchip dsPIC33FJ256GP710-I/PT 16-bit digital signal controller, 256 KB flash, TQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/16_bit_dspic33fj_256_kb_flash/tqfp_100/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2PFMFT`** or the three words **earn turkey weekend**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm industrial grade, silicon errata, programmed firmware, VCAP capacitance and ESR, crystal, programming pair, analog input limits and source impedance under faults and 0.4 mm paste registration.
- **board evidence** — UDB5 U1 DSPIC33FJ256GP710_ in TQFP-100-12X12MM R270. Converted pin labels missing. Original EAGLE U1 device connections and divider resistors confirm 24 and 25 are divided sense lines, not supply rails. All 100 EAGLE primary ports agree with PDF p. 13. Use C1RX and C1TX on pins 87&#x2013;88 despite the extra numeral in EAGLE. AVDD 30 at 3.3 V and AVSS 31 GND. AN1 pin 24 fed from A-5V via R6/R24 10k/10k and 22 nF C11, nominal 2.5 V. AN0 pin 25 fed from A-VCC via R3/R5 10k/10k plus 22 nF C10. 73/74 PGED2/PGEC2 and 85 VCAP/VDDCORE.
- **dimensions** — 12 &#x00D7; 12 body, 14 overall span, 1.00 nominal moulding, 1.20 maximum mounted height, 0.40 pitch.
- **land pattern** — C04-2100A and UDB5 have 1.50 &#x00D7; 0.20 lands at &#x00B1;6.70. KiCad has 1.475 &#x00D7; 0.20 at &#x00B1;6.6625. All are 0.4 pitch. Review stencil alignment.
- **marking** — PDF p. 299, PT 100-lead illustrated example reads dsPIC33FJ256 above GP710-I/PT. Rotate clockwise to move index from lower left into upper left. Omit logo, finish icon, date and trace line.
- **model reference** — KiCad TQFP-100_12x12mm_P0.4mm, nominal 1.10 overall. Three STEP material regions, index at negative X positive Y.
- **orientation** — Pin 1 COFS/RG15 upper left in PDF p. 13 and KiCad, count down left edge. No exposed pad. EAGLE pin 1 at &#x2212;6.7, +4.8 locally, R270 installed.
- **package reference** — DS70286C PDF pp. 304&#x2013;305 C04-100B PT and C04-2100A land pattern.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_16_bit_dspic33fj_256_kb_flash_tqfp_100_microchip_dspic33fj256gp710_i_pt` |
| Type | IC |
| Package / style | tqfp 100 |
| Outline | 14.0 &#x00D7; 14.0 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cpu | 16-bit dsPIC33FJ, 40 MIPS |
| Flash kb | 256 |
| Interfaces | 2 each CAN, UART, SPI, I&#x00B2;C, dual ADC with 32 channels. Pins 24/25 are analog inputs and do not have the 5 V designation. |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C industrial |
| Ram kb | 30 |
| Supply | 3.0&#x2013;3.6 V |





## Engineering drawings


[![Microchip dsPIC33FJ256GP710-I/PT 16-bit digital signal controller, 256 KB flash, TQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

DigiKey 1015442 identifies the industrial grade non-A 12 &#x00D7; 12 PT order. UDB5 omits the suffix. Do not substitute the 14 &#x00D7; 14 PF or the A revision without review.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 1.0 mm |
| Body Length | 12.0 mm |
| Body Width | 12.0 mm |
| Height | 1.1 mm |
| Length | 14.0 mm |
| Max Height | 1.2 mm |
| Pitch | 0.4 mm |
| Width | 14.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DSPIC33FJ256GP710-I/PT` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | COFS/RG15 | bidirectional |
| 2 | VDD | power_in |
| 3 | AN29/RE5 | bidirectional |
| 4 | AN30/RE6 | bidirectional |
| 5 | AN31/RE7 | bidirectional |
| 6 | AN16/T2CK/T7CK/RC1 | bidirectional |
| 7 | AN17/T3CK/T6CK/RC2 | bidirectional |
| 8 | AN18/T4CK/T9CK/RC3 | bidirectional |
| 9 | AN19/T5CK/T8CK/RC4 | bidirectional |
| 10 | SCK2/CN8/RG6 | bidirectional |
| 11 | SDI2/CN9/RG7 | bidirectional |
| 12 | SDO2/CN10/RG8 | bidirectional |
| 13 | ~{MCLR} | input |
| 14 | ~{SS2}/CN11/RG9 | bidirectional |
| 15 | VSS | power_in |
| 16 | VDD | power_in |
| 17 | TMS/RA0 | bidirectional |
| 18 | AN20/INT1/RA12 | bidirectional |
| 19 | AN21/INT2/RA13 | bidirectional |
| 20 | AN5/CN7/RB5 | bidirectional |
| 21 | AN4/CN6/RB4 | bidirectional |
| 22 | AN3/CN5/RB3 | bidirectional |
| 23 | AN2/~{SS1}/CN4/RB2 | bidirectional |
| 24 | PGEC3/AN1/CN3/RB1 | bidirectional |
| 25 | PGED3/AN0/CN2/RB0 | bidirectional |
| 26 | PGEC1/AN6/OCFA/RB6 | bidirectional |
| 27 | PGED1/AN7/RB7 | bidirectional |
| 28 | VREF-/RA9 | bidirectional |
| 29 | VREF+/RA10 | bidirectional |
| 30 | AVDD | power_in |
| 31 | AVSS | power_in |
| 32 | AN8/RB8 | bidirectional |
| 33 | AN9/RB9 | bidirectional |
| 34 | AN10/RB10 | bidirectional |
| 35 | AN11/RB11 | bidirectional |
| 36 | VSS | power_in |
| 37 | VDD | power_in |
| 38 | TCK/RA1 | bidirectional |
| 39 | U2RTS/RF13 | bidirectional |
| 40 | U2CTS/RF12 | bidirectional |
| 41 | AN12/RB12 | bidirectional |
| 42 | AN13/RB13 | bidirectional |
| 43 | AN14/RB14 | bidirectional |
| 44 | AN15/OCFB/CN12/RB15 | bidirectional |
| 45 | VSS | power_in |
| 46 | VDD | power_in |
| 47 | IC7/U1CTS/CN20/RD14 | bidirectional |
| 48 | IC8/U1RTS/CN21/RD15 | bidirectional |
| 49 | U2RX/CN17/RF4 | bidirectional |
| 50 | U2TX/CN18/RF5 | bidirectional |
| 51 | U1TX/RF3 | bidirectional |
| 52 | U1RX/RF2 | bidirectional |
| 53 | SDO1/RF8 | bidirectional |
| 54 | SDI1/RF7 | bidirectional |
| 55 | SCK1/INT0/RF6 | bidirectional |
| 56 | SDA1/RG3 | bidirectional |
| 57 | SCL1/RG2 | bidirectional |
| 58 | SCL2/RA2 | bidirectional |
| 59 | SDA2/RA3 | bidirectional |
| 60 | TDI/RA4 | bidirectional |
| 61 | TDO/RA5 | bidirectional |
| 62 | VDD | power_in |
| 63 | OSC1/CLKIN/RC12 | bidirectional |
| 64 | OSC2/CLKO/RC15 | bidirectional |
| 65 | VSS | power_in |
| 66 | INT3/RA14 | bidirectional |
| 67 | INT4/RA15 | bidirectional |
| 68 | IC1/RD8 | bidirectional |
| 69 | IC2/RD9 | bidirectional |
| 70 | IC3/RD10 | bidirectional |
| 71 | IC4/RD11 | bidirectional |
| 72 | OC1/RD0 | bidirectional |
| 73 | PGED2/SOSCI/CN1/RC13 | bidirectional |
| 74 | PGEC2/SOSCO/T1CK/CN0/RC14 | bidirectional |
| 75 | VSS | power_in |
| 76 | OC2/RD1 | bidirectional |
| 77 | OC3/RD2 | bidirectional |
| 78 | OC4/RD3 | bidirectional |
| 79 | IC5/RD12 | bidirectional |
| 80 | IC6/CN19/RD13 | bidirectional |
| 81 | OC5/CN13/RD4 | bidirectional |
| 82 | OC6/CN14/RD5 | bidirectional |
| 83 | OC7/CN15/RD6 | bidirectional |
| 84 | OC8/CN16/RD7 | bidirectional |
| 85 | VCAP/VDDCORE | passive |
| 86 | VDD | power_in |
| 87 | C1RX/RF0 | bidirectional |
| 88 | C1TX/RF1 | bidirectional |
| 89 | C2TX/RG1 | bidirectional |
| 90 | C2RX/RG0 | bidirectional |
| 91 | AN22/CN22/RA6 | bidirectional |
| 92 | AN23/CN23/RA7 | bidirectional |
| 93 | AN24/RE0 | bidirectional |
| 94 | AN25/RE1 | bidirectional |
| 95 | CSCK/RG14 | bidirectional |
| 96 | CSDI/RG12 | bidirectional |
| 97 | CSDO/RG13 | bidirectional |
| 98 | AN26/RE2 | bidirectional |
| 99 | AN27/RE3 | bidirectional |
| 100 | AN28/RE4 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/microchip-technology/DSPIC33FJ256GP710-I-PT/1015442)



Microchip DS70286C PDF pp. 5, 13, 260, 299, 304&#x2013;305 and 321. Use the non-A GP710 100-pin PT. Family table p. 5 confirms 256 KB and 30 KB RAM despite 64 KB typo in the example p. 321.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_16_bit_dspic33fj_256_kb_flash_tqfp_100_microchip_dspic33fj256gp710_i_pt)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `16_bit_dspic33fj_256_kb_flash` |
| 5 | `tqfp_100` |
| 14 | `microchip` |
| 15 | `dspic33fj256gp710_i_pt` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_16_bit_dspic33fj_256_kb_flash_tqfp_100_microchip_dspic33fj256gp710_i_pt.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_16_bit_dspic33fj_256_kb_flash_tqfp_100_microchip_dspic33fj256gp710_i_pt.kicad_mod) |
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
| **Tqfp-100 12x12mm p0.4mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/TQFP-100_12x12mm_P0.4mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_16_bit_dspic33fj_256_kb_flash_tqfp_100_microchip_dspic33fj256gp710_i_pt)



[Browse this category](../../navigation/electronic/ic/microcontroller/16_bit_dspic33fj_256_kb_flash/tqfp_100/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).