# NXP Kinetis MK22FN128VLH10 Cortex-M4F, 100 MHz, 128 KB flash, LQFP-64

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/kinetis_k22/lqfp_64/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`81Y3NU`** or the three words **solar finish setup**.






## Drawing and model handoff

- **assembly** — Board debugger needs firmware and appropriate licensing. A blank K22 does not act as a programmed on-board probe. Check USB supply, decoupling and debug access.
- **board evidence** — Rank 94. Both SparkFun RED-V layouts use D+5, D&#x2212;6, USBVDD7 at 3.3 V and DBG_RESET34. PTD7 pin 64 controls target reset. Legacy contacts 0.22 &#x00D7; 0.60 on 0.50 pitch. Validate debugger firmware before replacement.
- **dimensions** — 10 &#x00D7; 10 mm body per p. 68. Pitch 0.50 mm from both boards. Span 12 mm and height 1.50 mm from KiCad. Confirm against 98ASS23234W before mechanical release.
- **land pattern** — KiCad 16 terminals per side at 0.50 mm. Verify heel and toe allowance on short legacy contacts.
- **marking** — Exact sample https://rs.jlcpcb.com/smt-static/inner/image/component/8821991506189582336-C2056832/C2056832-%E7%99%BD.jpg shows MK22FN128 above VLH10. Omit mask set, branding and production fields. PDF p. 64 identifies orientation only.
- **model reference** — KiCad LQFP-64 10 mm body with illustrative pin dimple. Display envelope 12 &#x00D7; 12 &#x00D7; 1.50 mm.
- **orientation** — PTE0 at 1 upper left. Rotate text clockwise 90&#x00B0; from the image with small index and bevel at lower left.
- **package reference** — V grade LH 64-lead LQFP. Figure 30 top view. Alternate functions in NXP tables.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_microcontroller_kinetis_k22_lqfp_64_nxp_mk22fn128vlh10` |
| Type | IC |
| Package / style | lqfp 64 |
| Outline | 10.0 &#x00D7; 10.0 mm |
| Documented pins | 64 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Memory | 128 KB flash, 24 KB SRAM |
| Processor | Cortex-M4 with DSP and FPU, 100 MHz |
| Supply voltage | 1.71 to 3.6 V with separate USB and analog requirements |
| Temperature | &#x2212;40 to +105 &#x00B0;C |





## Engineering drawings


[![NXP Kinetis MK22FN128VLH10 Cortex-M4F, 100 MHz, 128 KB flash, LQFP-64 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Lead Span | 12.0 mm |
| Length | 10.0 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MK22FN128VLH10` |
| JLCPCB | [`C2056832`](https://jlcpcb.com/partdetail/C2056832) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PTE0 | bidirectional |
| 2 | PTE1 | bidirectional |
| 3 | VDD | power_in |
| 4 | VSS | power_in |
| 5 | USB0_DP | bidirectional |
| 6 | USB0_DM | bidirectional |
| 7 | USBVDD | power_in |
| 8 | NC | no_connect |
| 9 | ADC0_DP0/ADC1_DP3 | input |
| 10 | ADC0_DM0/ADC1_DM3 | input |
| 11 | ADC1_DP0/ADC0_DP3 | input |
| 12 | ADC1_DM0/ADC0_DM3 | input |
| 13 | VDDA | power_in |
| 14 | VREFH | power_in |
| 15 | VREFL | power_in |
| 16 | VSSA | power_in |
| 17 | VREF_OUT | output |
| 18 | DAC0_OUT | output |
| 19 | EXTAL32 | input |
| 20 | XTAL32 | output |
| 21 | VBAT | power_in |
| 22 | PTA0 | bidirectional |
| 23 | PTA1 | bidirectional |
| 24 | PTA2 | bidirectional |
| 25 | PTA3 | bidirectional |
| 26 | PTA4 | bidirectional |
| 27 | PTA5 | bidirectional |
| 28 | PTA12 | bidirectional |
| 29 | PTA13 | bidirectional |
| 30 | VDD | power_in |
| 31 | VSS | power_in |
| 32 | PTA18 | bidirectional |
| 33 | PTA19 | bidirectional |
| 34 | ~{RESET} | bidirectional |
| 35 | PTB0 | bidirectional |
| 36 | PTB1 | bidirectional |
| 37 | PTB2 | bidirectional |
| 38 | PTB3 | bidirectional |
| 39 | PTB16 | bidirectional |
| 40 | PTB17 | bidirectional |
| 41 | PTB18 | bidirectional |
| 42 | PTB19 | bidirectional |
| 43 | PTC0 | bidirectional |
| 44 | PTC1 | bidirectional |
| 45 | PTC2 | bidirectional |
| 46 | PTC3 | bidirectional |
| 47 | VSS | power_in |
| 48 | VDD | power_in |
| 49 | PTC4 | bidirectional |
| 50 | PTC5 | bidirectional |
| 51 | PTC6 | bidirectional |
| 52 | PTC7 | bidirectional |
| 53 | PTC8 | bidirectional |
| 54 | PTC9 | bidirectional |
| 55 | PTC10 | bidirectional |
| 56 | PTC11 | bidirectional |
| 57 | PTD0 | bidirectional |
| 58 | PTD1 | bidirectional |
| 59 | PTD2 | bidirectional |
| 60 | PTD3 | bidirectional |
| 61 | PTD4 | bidirectional |
| 62 | PTD5 | bidirectional |
| 63 | PTD6 | bidirectional |
| 64 | PTD7 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP K22P121M100SF9 Rev. 7 Aug 2016. Ratings and ordering pp. 1&#x2013;2, drawing reference p. 57, pin multiplexing pp. 57&#x2013;62, figure 30 p. 64, suffix p. 68.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_kinetis_k22_lqfp_64_nxp_mk22fn128vlh10)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `kinetis_k22` |
| 5 | `lqfp_64` |
| 14 | `nxp` |
| 15 | `mk22fn128vlh10` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_kinetis_k22_lqfp_64_nxp_mk22fn128vlh10.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_kinetis_k22_lqfp_64_nxp_mk22fn128vlh10.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_kinetis_k22_lqfp_64_nxp_mk22fn128vlh10)



[Browse this category](../../navigation/electronic/ic/microcontroller/kinetis_k22/lqfp_64/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).