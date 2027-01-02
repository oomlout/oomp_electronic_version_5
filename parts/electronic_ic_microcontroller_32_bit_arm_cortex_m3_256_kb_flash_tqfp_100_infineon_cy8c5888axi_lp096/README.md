# Infineon CY8C5888AXI-LP096 PSoC 5LP Cortex-M3 microcontroller, 256 KB, USB, TQFP-100

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m3_256_kb_flash/tqfp_100/infineon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7Q8NZI`** or the three words **ship priority treat**.






## Drawing and model handoff

- **assembly** — Verify boost disabled wiring, USB pair, VDDIO2 shield selection, VDDA/VDDD sequencing, analog reference and regulator bypass. Do not connect NC pins.
- **board evidence** — FreeSoC2 IC-12190. All 100 centres and 74 source labels checked. USB 35/36, VDDD 37/88 at 3.3 V, VDDA 65 at 5 V. VCCD 39/86 tied. VDDIO2 on Arduino rail. NC 40&#x2013;41 and 57&#x2013;62 open. VBOOST/VBAT grounded with IND open. Check P1[6] host control.
- **dimensions** — 14 mm square body, 16 mm lead span, 1.40 &#x00B1;0.05 body plus 0.05&#x2013;0.15 standoff, 1.60 overall maximum.
- **land pattern** — Stock KiCad TQFP-100 14 &#x00D7; 14, 0.50 pitch. Pads 0.30 &#x00D7; 1.475 at &#x00B1;7.6625 mm. Source 0.27 &#x00D7; 1.50 at &#x00B1;8.00. Review heel and toe before substituting.
- **marking** — Dot only as shown in figure 2-4. Fixed top legend and manufacturer logo for this revision unverified. Omit lot and date codes.
- **model reference** — KiCad 2025 TQFP100 STEP. Scale Z only from 1.10 to nominal 1.50 mm including standoff. Lead thickness illustrative.
- **orientation** — Figure 2-4 top view. Index at top left by P2[5], pins progress down left side. Pin 100 VDDIO2.
- **package reference** — AXI 100-pin TQFP without exposed pad. Use drawing 51-85048 over conflicting product summary dimensions. Exclude AXQ, CSP and QFN.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Infineon Technologies |
| OOMP ID | `electronic_ic_microcontroller_32_bit_arm_cortex_m3_256_kb_flash_tqfp_100_infineon_cy8c5888axi_lp096` |
| Type | IC |
| Package / style | tqfp 100 |
| Outline | 16.0 &#x00D7; 16.0 mm |
| Documented pins | 100 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Adc | One 20-bit delta sigma and two 12-bit SAR |
| Core | 80 MHz Arm Cortex-M3 |
| Eeprom kb | 2 |
| Flash kb | 256 |
| Io | 72 including two USB pins |
| Sram kb | 64 |
| Supply | 1.71 to 5.5 V, observe domain constraints |





## Engineering drawings


[![Infineon CY8C5888AXI-LP096 PSoC 5LP Cortex-M3 microcontroller, 256 KB, USB, TQFP-100 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 1.4 mm |
| Body Length | 14.0 mm |
| Body Width | 14.0 mm |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 16.0 mm |
| Maximum Height | 1.6 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CY8C5888AXI-LP096` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P2[5] | bidirectional |
| 2 | P2[6] | bidirectional |
| 3 | P2[7] | bidirectional |
| 4 | P12[4] | bidirectional |
| 5 | P12[5] | bidirectional |
| 6 | P6[4] | bidirectional |
| 7 | P6[5] | bidirectional |
| 8 | P6[6] | bidirectional |
| 9 | P6[7] | bidirectional |
| 10 | VSSB | power_in |
| 11 | IND | passive |
| 12 | VBOOST | passive |
| 13 | VBAT | power_in |
| 14 | VSSD | power_in |
| 15 | XRES | input |
| 16 | P5[0] | bidirectional |
| 17 | P5[1] | bidirectional |
| 18 | P5[2] | bidirectional |
| 19 | P5[3] | bidirectional |
| 20 | P1[0] | bidirectional |
| 21 | P1[1] | bidirectional |
| 22 | P1[2] | bidirectional |
| 23 | P1[3] | bidirectional |
| 24 | P1[4] | bidirectional |
| 25 | P1[5] | bidirectional |
| 26 | VDDIO1 | power_in |
| 27 | P1[6] | bidirectional |
| 28 | P1[7] | bidirectional |
| 29 | P12[6] | bidirectional |
| 30 | P12[7] | bidirectional |
| 31 | P5[4] | bidirectional |
| 32 | P5[5] | bidirectional |
| 33 | P5[6] | bidirectional |
| 34 | P5[7] | bidirectional |
| 35 | P15[6]/D+ | bidirectional |
| 36 | P15[7]/D- | bidirectional |
| 37 | VDDD | power_in |
| 38 | VSSD | power_in |
| 39 | VCCD | passive |
| 40 | NC | no_connect |
| 41 | NC | no_connect |
| 42 | P15[0] | bidirectional |
| 43 | P15[1] | bidirectional |
| 44 | P3[0] | bidirectional |
| 45 | P3[1] | bidirectional |
| 46 | P3[2] | bidirectional |
| 47 | P3[3] | bidirectional |
| 48 | P3[4] | bidirectional |
| 49 | P3[5] | bidirectional |
| 50 | VDDIO3 | power_in |
| 51 | P3[6] | bidirectional |
| 52 | P3[7] | bidirectional |
| 53 | P12[0] | bidirectional |
| 54 | P12[1] | bidirectional |
| 55 | P15[2] | bidirectional |
| 56 | P15[3] | bidirectional |
| 57 | NC | no_connect |
| 58 | NC | no_connect |
| 59 | NC | no_connect |
| 60 | NC | no_connect |
| 61 | NC | no_connect |
| 62 | NC | no_connect |
| 63 | VCCA | passive |
| 64 | VSSA | power_in |
| 65 | VDDA | power_in |
| 66 | VSSD | power_in |
| 67 | P12[2] | bidirectional |
| 68 | P12[3] | bidirectional |
| 69 | P4[0] | bidirectional |
| 70 | P4[1] | bidirectional |
| 71 | P0[0] | bidirectional |
| 72 | P0[1] | bidirectional |
| 73 | P0[2] | bidirectional |
| 74 | P0[3] | bidirectional |
| 75 | VDDIO0 | power_in |
| 76 | P0[4] | bidirectional |
| 77 | P0[5] | bidirectional |
| 78 | P0[6] | bidirectional |
| 79 | P0[7] | bidirectional |
| 80 | P4[2] | bidirectional |
| 81 | P4[3] | bidirectional |
| 82 | P4[4] | bidirectional |
| 83 | P4[5] | bidirectional |
| 84 | P4[6] | bidirectional |
| 85 | P4[7] | bidirectional |
| 86 | VCCD | passive |
| 87 | VSSD | power_in |
| 88 | VDDD | power_in |
| 89 | P6[0] | bidirectional |
| 90 | P6[1] | bidirectional |
| 91 | P6[2] | bidirectional |
| 92 | P6[3] | bidirectional |
| 93 | P15[4] | bidirectional |
| 94 | P15[5] | bidirectional |
| 95 | P2[0] | bidirectional |
| 96 | P2[1] | bidirectional |
| 97 | P2[2] | bidirectional |
| 98 | P2[3] | bidirectional |
| 99 | P2[4] | bidirectional |
| 100 | VDDIO2 | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.infineon.com/part/CY8C5888AXI-LP096)



Infineon / Cypress 001-84932 Rev. *O. PDF pp. 9, 13, 128, 131 (printed pp. 8, 12, 127, 130). Figs. 2-4 and 13-2, drawing 51-85048 *K.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_32_bit_arm_cortex_m3_256_kb_flash_tqfp_100_infineon_cy8c5888axi_lp096)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `32_bit_arm_cortex_m3_256_kb_flash` |
| 5 | `tqfp_100` |
| 14 | `infineon` |
| 15 | `cy8c5888axi_lp096` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_32_bit_arm_cortex_m3_256_kb_flash_tqfp_100_infineon_cy8c5888axi_lp096.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_32_bit_arm_cortex_m3_256_kb_flash_tqfp_100_infineon_cy8c5888axi_lp096.kicad_mod) |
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
| **Tqfp-100 14x14mm p0.5mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/TQFP-100_14x14mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_32_bit_arm_cortex_m3_256_kb_flash_tqfp_100_infineon_cy8c5888axi_lp096)



[Browse this category](../../navigation/electronic/ic/microcontroller/32_bit_arm_cortex_m3_256_kb_flash/tqfp_100/infineon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).