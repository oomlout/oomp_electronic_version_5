# Infineon Cypress PSoC 5LP CY8C5868LTI-LP039, 67 MHz Cortex-M3, QFN-68

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/psoc_5lp/qfn_68/infineon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9620KS`** or the three words **turtle shield ahead**.






## Drawing and model handoff

- **assembly** — Prefer EP69 to VSSD per note 3. Check bypass capacitors, VDDIO domain associations and programmer image before use.
- **board evidence** — Rank 92. FreeSoC2 U7 uses 3.3 V digital supply and separate VDDIO. Variable Load U1 uses 5 V digital supply and 3.3 V on VDDIO2. Both ground EP69, VBAT, VSSB and VBOOST. XRES10 and SWD11/12 match. Original EP lands omit paste.
- **dimensions** — 8 &#x00B1;0.1 mm square, 1.00 mm max height, 5.70 &#x00B1;0.10 mm exposed pad, pitch 0.40 mm, terminals 0.20 &#x00D7; 0.40 mm.
- **land pattern** — Both layouts support 0.60 &#x00D7; 0.20 mm lands centred 3.90 mm from origin, with 5.70 mm centre copper. Four by four 1.10 mm stencil windows give 59.6% coverage as a starting point. Verify against AN72845.
- **marking** — PDF p. 131 shows a pin-one dot. SparkFun Variable Load Kit image 14449-02 at https://www.sparkfun.com/sparkfun-variable-load-kit.html shows lettering too small to transcribe. DigiKey image is generic and JLC has no sample. Index-only provisional scene, literal unresolved.
- **model reference** — Cypress fig. 13-1 at maximum height. Simplified metal tips, finish, dot and underside pin index.
- **orientation** — P2[6] at upper left by dot, numbering counterclockwise. D+22 D&#x2212;23.
- **package reference** — 68-lead LT QFN, industrial PSoC 5LP, part ID 0x2E127069. Do not use the 100-pin part.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Infineon |
| OOMP ID | `electronic_ic_microcontroller_psoc_5lp_qfn_68_infineon_cy8c5868lti_lp039` |
| Type | IC |
| Package / style | qfn 68 |
| Outline | 8.0 &#x00D7; 8.0 mm |
| Documented pins | 69 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Memory | 256 KB flash, 64 KB SRAM, 2 KB EEPROM |
| Processor | 67 MHz Arm Cortex-M3, USB, 48 I/O |
| Supply | 1.71&#x2013;5.5 V per domain rules. VCCA and VCCD are regulator nodes. See supply configurations before connecting. |





## Engineering drawings


[![Infineon Cypress PSoC 5LP CY8C5868LTI-LP039, 67 MHz Cortex-M3, QFN-68 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 5.7 mm |
| Height | 1.0 mm |
| Lead Pitch | 0.4 mm |
| Length | 8.0 mm |
| Width | 8.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CY8C5868LTI-LP039` |
| JLCPCB | [`C2959267`](https://jlcpcb.com/partdetail/C2959267) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P2[6] | bidirectional |
| 2 | P2[7] | bidirectional |
| 3 | P12[4] | bidirectional |
| 4 | P12[5] | bidirectional |
| 5 | VSSB | power_in |
| 6 | IND | passive |
| 7 | VBOOST | passive |
| 8 | VBAT | power_in |
| 9 | VSSD | power_in |
| 10 | ~{XRES} | input |
| 11 | P1[0]/SWDIO | bidirectional |
| 12 | P1[1]/SWDCK | bidirectional |
| 13 | P1[2] | bidirectional |
| 14 | P1[3]/TDO | bidirectional |
| 15 | P1[4]/TDI | bidirectional |
| 16 | P1[5] | bidirectional |
| 17 | VDDIO1 | power_in |
| 18 | P1[6] | bidirectional |
| 19 | P1[7] | bidirectional |
| 20 | P12[6] | bidirectional |
| 21 | P12[7] | bidirectional |
| 22 | P15[6]/D+ | bidirectional |
| 23 | P15[7]/D- | bidirectional |
| 24 | VDDD | power_in |
| 25 | VSSD | power_in |
| 26 | VCCD | passive |
| 27 | P15[0] | bidirectional |
| 28 | P15[1] | bidirectional |
| 29 | P3[0] | bidirectional |
| 30 | P3[1] | bidirectional |
| 31 | P3[2] | bidirectional |
| 32 | P3[3] | bidirectional |
| 33 | P3[4] | bidirectional |
| 34 | P3[5] | bidirectional |
| 35 | VDDIO3 | power_in |
| 36 | P3[6] | bidirectional |
| 37 | P3[7] | bidirectional |
| 38 | P12[0] | bidirectional |
| 39 | P12[1] | bidirectional |
| 40 | P15[2] | bidirectional |
| 41 | P15[3] | bidirectional |
| 42 | VCCA | passive |
| 43 | VSSA | power_in |
| 44 | VDDA | power_in |
| 45 | VSSD | power_in |
| 46 | P12[2] | bidirectional |
| 47 | P12[3] | bidirectional |
| 48 | P0[0] | bidirectional |
| 49 | P0[1] | bidirectional |
| 50 | P0[2] | bidirectional |
| 51 | P0[3] | bidirectional |
| 52 | VDDIO0 | power_in |
| 53 | P0[4] | bidirectional |
| 54 | P0[5] | bidirectional |
| 55 | P0[6] | bidirectional |
| 56 | P0[7] | bidirectional |
| 57 | VCCD | passive |
| 58 | VSSD | power_in |
| 59 | VDDD | power_in |
| 60 | P15[4] | bidirectional |
| 61 | P15[5] | bidirectional |
| 62 | P2[0] | bidirectional |
| 63 | P2[1] | bidirectional |
| 64 | P2[2] | bidirectional |
| 65 | P2[3] | bidirectional |
| 66 | P2[4] | bidirectional |
| 67 | VDDIO2 | power_in |
| 68 | P2[5] | bidirectional |
| 69 | EP_VSSD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Cypress 001-84932 Rev. *N, Infineon cover. PDF pp. 2, 8 fig. 2-3, 128 order LP039 and 131 fig. 13-1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_psoc_5lp_qfn_68_infineon_cy8c5868lti_lp039)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `psoc_5lp` |
| 5 | `qfn_68` |
| 14 | `infineon` |
| 15 | `cy8c5868lti_lp039` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_psoc_5lp_qfn_68_infineon_cy8c5868lti_lp039.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_psoc_5lp_qfn_68_infineon_cy8c5868lti_lp039.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_psoc_5lp_qfn_68_infineon_cy8c5868lti_lp039)



[Browse this category](../../navigation/electronic/ic/microcontroller/psoc_5lp/qfn_68/infineon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).