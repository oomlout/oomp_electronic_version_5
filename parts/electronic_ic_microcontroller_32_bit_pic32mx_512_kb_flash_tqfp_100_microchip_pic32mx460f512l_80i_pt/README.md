# Microchip PIC32MX460F512L-80I/PT 80 MHz USB OTG microcontroller, 512 KB flash, TQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_pic32mx_512_kb_flash/tqfp_100/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3RLUZD`** or the three words **gauge fashion vicious**.






## Drawing and model handoff

- **assembly** — Confirm industrial grade, silicon errata, bootloader and USB connector selection. Check all supply bypassing, VCAP capacitance and ESR, ENVREG strap, USB voltage and 0.4 mm paste registration.
- **board evidence** — Both SparkFun UBW32 MX460 U1 site arrays agree. 26/27 PGC/PGD, 54 VBUS, 55 and 86 at 3.3 V, 56/57 D&#x2212;/D+, 85 N$110. Hardware revision original board has C4 100 nF and C5 10 &#x00B5;F on 85. Second EAGLE identity unavailable. Correct legacy SCKI at 70 to SCK1.
- **dimensions** — 12 &#x00D7; 12 body, 14 overall span, 1.00 nominal moulding, 1.20 maximum mounted height, 0.40 pitch.
- **land pattern** — KiCad lands 1.475 &#x00D7; 0.20 at &#x00B1;6.6625. UBW32 1.50 &#x00D7; 0.20 at &#x00B1;6.70. Rotate to put pin 1 at lower left on source footprint.
- **marking** — LCSC C635728 top photo confirms PIC32MX460F then 512L-80I/PT. Turn clockwise so index at lower left moves upper left. Omit logo, finish icon and production line.
- **model reference** — KiCad TQFP-100_12x12mm_P0.4mm, nominal 1.10 overall. Three STEP material regions, index at negative X positive Y.
- **orientation** — Pin 1 RG15 by index at upper left, count down left edge. No exposed pad. Use USB package, VUSB 55 and SCK1 70.
- **package reference** — Microchip PT plastic thin quad flatpack, 100 leads. DS61143H p.197.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_32_bit_pic32mx_512_kb_flash_tqfp_100_microchip_pic32mx460f512l_80i_pt` |
| Type | IC |
| Package / style | tqfp 100 |
| Outline | 14.0 &#x00D7; 14.0 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Boot flash kb | 12 |
| Cpu | 32-bit MIPS M4K |
| Flash kb | 512 |
| Maximum frequency mhz | 80 |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C industrial |
| Ram kb | 32 |
| Supply | VDD 2.3&#x2013;3.6 V, check USB requirements separately |





## Engineering drawings


[![Microchip PIC32MX460F512L-80I/PT 80 MHz USB OTG microcontroller, 512 KB flash, TQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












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
| Manufacturer part number | `PIC32MX460F512L-80I/PT` |
| JLCPCB | [`C635728`](https://jlcpcb.com/partdetail/C635728) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RG15 | bidirectional |
| 2 | VDD | power_in |
| 3 | PMD5/RE5 | bidirectional |
| 4 | PMD6/RE6 | bidirectional |
| 5 | PMD7/RE7 | bidirectional |
| 6 | T2CK/RC1 | bidirectional |
| 7 | T3CK/RC2 | bidirectional |
| 8 | T4CK/RC3 | bidirectional |
| 9 | T5CK/SDI1/RC4 | bidirectional |
| 10 | SCK2/PMA5/CN8/RG6 | bidirectional |
| 11 | SDI2/PMA4/CN9/RG7 | bidirectional |
| 12 | SDO2/PMA3/CN10/RG8 | bidirectional |
| 13 | ~{MCLR} | input |
| 14 | ~{SS2}/PMA2/CN11/RG9 | bidirectional |
| 15 | VSS | power_in |
| 16 | VDD | power_in |
| 17 | TMS/RA0 | bidirectional |
| 18 | INT1/RE8 | bidirectional |
| 19 | INT2/RE9 | bidirectional |
| 20 | AN5/C1IN+/VBUSON/CN7/RB5 | bidirectional |
| 21 | AN4/C1IN-/CN6/RB4 | bidirectional |
| 22 | AN3/C2IN+/CN5/RB3 | bidirectional |
| 23 | AN2/C2IN-/CN4/RB2 | bidirectional |
| 24 | PGEC1/AN1/CN3/RB1 | bidirectional |
| 25 | PGED1/AN0/CN2/RB0 | bidirectional |
| 26 | PGEC2/AN6/OCFA/RB6 | bidirectional |
| 27 | PGED2/AN7/RB7 | bidirectional |
| 28 | VREF-/CVREF-/PMA7/RA9 | bidirectional |
| 29 | VREF+/CVREF+/PMA6/RA10 | bidirectional |
| 30 | AVDD | power_in |
| 31 | AVSS | power_in |
| 32 | AN8/C1OUT/RB8 | bidirectional |
| 33 | AN9/C2OUT/RB9 | bidirectional |
| 34 | AN10/CVREFOUT/PMA13/RB10 | bidirectional |
| 35 | AN11/PMA12/RB11 | bidirectional |
| 36 | VSS | power_in |
| 37 | VDD | power_in |
| 38 | TCK/RA1 | bidirectional |
| 39 | ~{U2RTS}/RF13 | bidirectional |
| 40 | ~{U2CTS}/RF12 | bidirectional |
| 41 | AN12/PMA11/RB12 | bidirectional |
| 42 | AN13/PMA10/RB13 | bidirectional |
| 43 | AN14/PMALH/PMA1/RB14 | bidirectional |
| 44 | AN15/OCFB/PMALL/PMA0/CN12/RB15 | bidirectional |
| 45 | VSS | power_in |
| 46 | VDD | power_in |
| 47 | ~{U1CTS}/CN20/RD14 | bidirectional |
| 48 | ~{U1RTS}/CN21/RD15 | bidirectional |
| 49 | U2RX/PMA9/CN17/RF4 | bidirectional |
| 50 | U2TX/PMA8/CN18/RF5 | bidirectional |
| 51 | USBID/RF3 | bidirectional |
| 52 | U1RX/RF2 | bidirectional |
| 53 | U1TX/RF8 | bidirectional |
| 54 | VBUS | input |
| 55 | VUSB | power_in |
| 56 | D-/RG3 | bidirectional |
| 57 | D+/RG2 | bidirectional |
| 58 | SCL2/RA2 | bidirectional |
| 59 | SDA2/RA3 | bidirectional |
| 60 | TDI/RA4 | bidirectional |
| 61 | TDO/RA5 | bidirectional |
| 62 | VDD | power_in |
| 63 | OSC1/CLKI/RC12 | bidirectional |
| 64 | OSC2/CLKO/RC15 | bidirectional |
| 65 | VSS | power_in |
| 66 | SCL1/INT3/RA14 | bidirectional |
| 67 | SDA1/INT4/RA15 | bidirectional |
| 68 | RTCC/IC1/RD8 | bidirectional |
| 69 | ~{SS1}/IC2/RD9 | bidirectional |
| 70 | SCK1/IC3/PMCS2/PMA15/RD10 | bidirectional |
| 71 | IC4/PMCS1/PMA14/RD11 | bidirectional |
| 72 | SDO1/OC1/INT0/RD0 | bidirectional |
| 73 | SOSCI/CN1/RC13 | bidirectional |
| 74 | SOSCO/T1CK/CN0/RC14 | bidirectional |
| 75 | VSS | power_in |
| 76 | OC2/RD1 | bidirectional |
| 77 | OC3/RD2 | bidirectional |
| 78 | OC4/RD3 | bidirectional |
| 79 | PMD12/IC5/RD12 | bidirectional |
| 80 | PMD13/CN19/RD13 | bidirectional |
| 81 | OC5/PMWR/CN13/RD4 | bidirectional |
| 82 | PMRD/CN14/RD5 | bidirectional |
| 83 | PMD14/CN15/RD6 | bidirectional |
| 84 | PMD15/CN16/RD7 | bidirectional |
| 85 | VCAP/VCORE | passive |
| 86 | ENVREG | input |
| 87 | PMD11/RF0 | bidirectional |
| 88 | PMD10/RF1 | bidirectional |
| 89 | PMD9/RG1 | bidirectional |
| 90 | PMD8/RG0 | bidirectional |
| 91 | TRCLK/RA6 | bidirectional |
| 92 | TRD3/RA7 | bidirectional |
| 93 | PMD0/RE0 | bidirectional |
| 94 | PMD1/RE1 | bidirectional |
| 95 | TRD2/RG14 | bidirectional |
| 96 | TRD1/RG12 | bidirectional |
| 97 | TRD0/RG13 | bidirectional |
| 98 | PMD2/RE2 | bidirectional |
| 99 | PMD3/RE3 | bidirectional |
| 100 | PMD4/RE4 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS61143H pp.5,14,22&#x2013;29,152,191,197,213. Use 100-pin USB diagram. Industrial suffix proposed from LCSC C635728. Neither PCB specifies grade.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_pic32mx_512_kb_flash_tqfp_100_microchip_pic32mx460f512l_80i_pt)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_pic32mx_512_kb_flash` |
| 5 | `tqfp_100` |
| 14 | `microchip` |
| 15 | `pic32mx460f512l_80i_pt` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_pic32mx_512_kb_flash_tqfp_100_microchip_pic32mx460f512l_80i_pt.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_pic32mx_512_kb_flash_tqfp_100_microchip_pic32mx460f512l_80i_pt.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_pic32mx_512_kb_flash_tqfp_100_microchip_pic32mx460f512l_80i_pt)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_pic32mx_512_kb_flash/tqfp_100/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).