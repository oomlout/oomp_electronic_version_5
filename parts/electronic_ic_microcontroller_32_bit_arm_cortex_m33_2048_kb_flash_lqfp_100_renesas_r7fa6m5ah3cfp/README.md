# Renesas R7FA6M5AH3CFP 200 MHz Arm Cortex-M33, 2 MB, LQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m33_2048_kb_flash/lqfp_100/renesas/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3N2Z9P`** or the three words **front modify end**.






## Drawing and model handoff

- **assembly** — Verify packing suffix, board revision and boot mode. Check VCL capacitors, analogue reference and supply sequencing. Do not assume CAN FD or use CFB 144-pin.
- **board evidence** — SparkFun Thing Plus IC-20781 U1. 1/2 SCL/SDA, 8 battery, 27/28 USB D&#x2212;/D+, 50/51 SWD, 71&#x2013;75 QSPI with select 77. AGND 86/89/90.
- **dimensions** — 14 &#x00B1;0.1 square, lead span 16 &#x00B1;0.2, nominal lead 0.2 on 0.5 pitch. 1.4 mold plus estimated 0.10 standoff. Height 1.70 max.
- **land pattern** — KiCad 1.60 &#x00D7; 0.30 at &#x00B1;7.675 versus board 1.10 &#x00D7; 0.25 at &#x00B1;7.55. Same 0.50 pitch and 6.00 end offsets.
- **marking** — R7FA6M5AH3CFP upright with small dot lower left in SparkFun hookup guide RA6M5.png. Retain top line only, omit variable production code.
- **model reference** — Reviewed KiCad LQFP-100, pin index and lettering placement approximate.
- **orientation** — Fig. 1.7 p. 22 pin 1 lower left on bottom edge. Rotate clockwise to KiCad pin 1 upper left on left edge. P400 first and P000 last.
- **package reference** — PLQP0100KB-B 100-pin low-profile QFP. AH3CFP is the photographed 2 MB classical CAN version.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Renesas |
| OOMP ID | `electronic_ic_microcontroller_32_bit_arm_cortex_m33_2048_kb_flash_lqfp_100_renesas_r7fa6m5ah3cfp` |
| Type | IC |
| Package / style | lqfp 100 |
| Outline | 16.0 &#x00D7; 16.0 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interfaces | Classical CAN only, USB FS, SDHI, QSPI, SCI and I&#x00B2;C. Check pin mux on pp. 23&#x2013;28. |
| Memory | 2 MB code flash, 8 KB data flash, 512 KB SRAM |
| Processor | Arm Cortex-M33, up to 200 MHz |
| Supply voltage | 2.7&#x2013;3.6 V, 3.0&#x2013;3.6 V with USB. Tie VCC_USB and AVCC0 to VCC. |
| Temperature | &#x2212;40 to +105 &#x00B0;C with derating above 85 &#x00B0;C |





## Engineering drawings


[![Renesas R7FA6M5AH3CFP 200 MHz Arm Cortex-M33, 2 MB, LQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 14.0 mm |
| Body Width | 14.0 mm |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 16.0 mm |
| Maximum Height | 1.7 mm |
| Overall Width Across Leads | 16.0 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `R7FA6M5AH3CFP` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P400 | bidirectional |
| 2 | P401 | bidirectional |
| 3 | P402 | bidirectional |
| 4 | P403 | bidirectional |
| 5 | P404 | bidirectional |
| 6 | P405 | bidirectional |
| 7 | P406 | bidirectional |
| 8 | VBATT | power_in |
| 9 | VCL0 | passive |
| 10 | XCIN | input |
| 11 | XCOUT | output |
| 12 | VSS | power_in |
| 13 | P213/XTAL | bidirectional |
| 14 | P212/EXTAL | bidirectional |
| 15 | VCC | power_in |
| 16 | P708 | bidirectional |
| 17 | P415 | bidirectional |
| 18 | P414 | bidirectional |
| 19 | P413 | bidirectional |
| 20 | P412 | bidirectional |
| 21 | P411 | bidirectional |
| 22 | P410 | bidirectional |
| 23 | P409 | bidirectional |
| 24 | P408 | bidirectional |
| 25 | P407 | bidirectional |
| 26 | VSS_USB | power_in |
| 27 | USB_DM | bidirectional |
| 28 | USB_DP | bidirectional |
| 29 | VCC_USB | power_in |
| 30 | P207 | bidirectional |
| 31 | P206 | bidirectional |
| 32 | P205 | bidirectional |
| 33 | P214 | bidirectional |
| 34 | P211 | bidirectional |
| 35 | P210 | bidirectional |
| 36 | P209 | bidirectional |
| 37 | P208 | bidirectional |
| 38 | ~{RES} | input |
| 39 | P201/MD | bidirectional |
| 40 | P200/NMI | bidirectional |
| 41 | P307 | bidirectional |
| 42 | P306 | bidirectional |
| 43 | P305 | bidirectional |
| 44 | P304 | bidirectional |
| 45 | VSS | power_in |
| 46 | VCC | power_in |
| 47 | P303 | bidirectional |
| 48 | P302 | bidirectional |
| 49 | P301 | bidirectional |
| 50 | P300/TCK/SWCLK | bidirectional |
| 51 | P108/TMS/SWDIO | bidirectional |
| 52 | P109/TDO | bidirectional |
| 53 | P110/TDI | bidirectional |
| 54 | P111 | bidirectional |
| 55 | P112 | bidirectional |
| 56 | P113 | bidirectional |
| 57 | P114 | bidirectional |
| 58 | P115 | bidirectional |
| 59 | P608 | bidirectional |
| 60 | P609 | bidirectional |
| 61 | P610 | bidirectional |
| 62 | VCC | power_in |
| 63 | VSS | power_in |
| 64 | VCL | passive |
| 65 | P602 | bidirectional |
| 66 | P601 | bidirectional |
| 67 | P600 | bidirectional |
| 68 | P107 | bidirectional |
| 69 | P106 | bidirectional |
| 70 | P105 | bidirectional |
| 71 | P104 | bidirectional |
| 72 | P103 | bidirectional |
| 73 | P102 | bidirectional |
| 74 | P101 | bidirectional |
| 75 | P100 | bidirectional |
| 76 | P500 | bidirectional |
| 77 | P501 | bidirectional |
| 78 | P502 | bidirectional |
| 79 | P503 | bidirectional |
| 80 | P504 | bidirectional |
| 81 | P505 | bidirectional |
| 82 | VCC | power_in |
| 83 | VSS | power_in |
| 84 | P015 | bidirectional |
| 85 | P014 | bidirectional |
| 86 | VREFL | input |
| 87 | VREFH | input |
| 88 | AVCC0 | power_in |
| 89 | AVSS0 | power_in |
| 90 | VREFL0 | input |
| 91 | VREFH0 | input |
| 92 | P008 | bidirectional |
| 93 | P007 | bidirectional |
| 94 | P006 | bidirectional |
| 95 | P005 | bidirectional |
| 96 | P004 | bidirectional |
| 97 | P003 | bidirectional |
| 98 | P002 | bidirectional |
| 99 | P001 | bidirectional |
| 100 | P000 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-thing-plus-ra6m5.html)



RA6M5 R01DS0366EJ0150 Rev.1.50 pp. 8, 22&#x2013;30, 115. SparkFun Thing Plus hookup guide RA6M5.png shows exact AH3CFP device. Product URL describes the board. Confirm packing suffix separately.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_arm_cortex_m33_2048_kb_flash_lqfp_100_renesas_r7fa6m5ah3cfp)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_arm_cortex_m33_2048_kb_flash` |
| 5 | `lqfp_100` |
| 14 | `renesas` |
| 15 | `r7fa6m5ah3cfp` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_arm_cortex_m33_2048_kb_flash_lqfp_100_renesas_r7fa6m5ah3cfp.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_arm_cortex_m33_2048_kb_flash_lqfp_100_renesas_r7fa6m5ah3cfp.kicad_mod) |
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
| **Lqfp-100 14x14mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/LQFP-100_14x14mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_arm_cortex_m33_2048_kb_flash_lqfp_100_renesas_r7fa6m5ah3cfp)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m33_2048_kb_flash/lqfp_100/renesas/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).