# NXP MKL26Z128VFM4 Kinetis KL26 48 MHz Cortex-M0+ MCU, 128 KB flash, USB, HVQFN-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/kinetis_kl26/hvqfn_32/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`18JZUG`** or the three words **cabbage scrub repeat**.






## Drawing and model handoff

- **assembly** — Hold for pad 33 grounding and clearance review, VOUT33 capacitor per p37, reset net and GPIO mode verification. Load appropriate DAPLink firmware. Check oscillator and USB operation before substitution.
- **board evidence** — Artemis Dev Kit U1 R180 IC-15168. 3.3 V pins 7/15, V_USB 6, grounds 2/8/16. Legacy NC labels include wired SWD and boot pins. 32 PTD7 shares !INTFC_RST with 19 despite USB_VBUS label. VOUT33 has no connection.
- **dimensions** — 5 &#x00D7; 5 mm, 0.8&#x2013;1.0 high, pitch 0.5, EP 3.50&#x2013;3.70 square. Terminal 0.18&#x2013;0.30 wide by 0.30&#x2013;0.50.
- **land pattern** — Official 3.60 EP footprint at drawing midpoint. 0.80 &#x00D7; 0.25 lands on 4.90 rows. Legacy QFN-32-NOPAD has 0.80 &#x00D7; 0.2846 lands on 5.00 rows, pin 1 lower left and no EP land. Rotate catalogue pattern 90&#x00B0; CCW to overlay local coordinates.
- **marking** — SparkFun ADK_top_interface_chip.jpg U1 at x132&#x2013;193, y306&#x2013;371. Rotate photo 180&#x00B0; to read M26M7V with dot lower left. Rotate text clockwise onto KiCad body. Omit logo, mask and trace lines.
- **model reference** — KiCad display STEP 5 &#x00D7; 5 QFN32, 3.70 EP at drawing upper limit, scale 0.85 height to nominal 0.90. Letter spacing approximate.
- **orientation** — Figure 24 p54 pin 1 PTE0 upper left, EP 33 per KiCad. USB D+ pin 3, D&#x2212; 4, SWD clock 10, data 13, EXTAL0/XTAL0 17/18 and reset 19.
- **package reference** — 32-pin FM per NXP p55. HVQFN32 SOT617-17, exact active part per NXP product listing. Blank chip.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_microcontroller_kinetis_kl26_hvqfn_32_nxp_mkl26z128vfm4` |
| Type | IC |
| Package / style | hvqfn 32 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Flash kb | 128 |
| Frequency max mhz | 48 |
| Gpio count | 23 |
| Sram kb | 16 |
| Supply voltage | VDD and VDDA 1.71 to 3.6 V within 0.1 V of each other |
| Temperature | &#x2212;40 to +105 &#x00B0;C |
| Usb regulator input | 2.7 to 5.5 V |
| Usb regulator output | COUT 1.76&#x2013;8.16 &#x00B5;F, typical 2.2 &#x00B5;F, ESR 1&#x2013;100 m&#x03A9; |





## Engineering drawings


[![NXP MKL26Z128VFM4 Kinetis KL26 48 MHz Cortex-M0+ MCU, 128 KB flash, USB, HVQFN-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.6 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 5.0 mm |
| Maximum Height | 1.0 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.24 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MKL26Z128VFM4` |
| JLCPCB | [`C1338088`](https://jlcpcb.com/partdetail/C1338088) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PTE0 | bidirectional |
| 2 | VSS | power_in |
| 3 | USB0_DP | bidirectional |
| 4 | USB0_DM | bidirectional |
| 5 | VOUT33 | power_out |
| 6 | VREGIN | power_in |
| 7 | VDDA | power_in |
| 8 | VSSA | power_in |
| 9 | PTE30 | bidirectional |
| 10 | PTA0 | bidirectional |
| 11 | PTA1 | bidirectional |
| 12 | PTA2 | bidirectional |
| 13 | PTA3 | bidirectional |
| 14 | PTA4 | bidirectional |
| 15 | VDD | power_in |
| 16 | VSS | passive |
| 17 | PTA18 | bidirectional |
| 18 | PTA19 | bidirectional |
| 19 | PTA20 | bidirectional |
| 20 | PTB0/LLWU_P5 | bidirectional |
| 21 | PTB1 | bidirectional |
| 22 | PTC1/LLWU_P6/RTC_CLKIN | bidirectional |
| 23 | PTC2 | bidirectional |
| 24 | PTC3/LLWU_P7 | bidirectional |
| 25 | PTC4/LLWU_P8 | bidirectional |
| 26 | PTC5/LLWU_P9 | bidirectional |
| 27 | PTC6/LLWU_P10 | bidirectional |
| 28 | PTC7 | bidirectional |
| 29 | PTD4/LLWU_P14 | bidirectional |
| 30 | PTD5 | bidirectional |
| 31 | PTD6/LLWU_P15 | bidirectional |
| 32 | PTD7 | bidirectional |
| 33 | EPAD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP KL26P64M48SF5 rev 5 pp1&#x2013;2, 6, 37, 48&#x2013;51, 54&#x2013;55 and SOT617-17 98ASA00473D rev B pp2&#x2013;3 in queue/601_1100/evidence/781. SparkFun DEV-16828 guide identifies exact interface chip. LCSC C1338088 tray. Firmware separate.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_kinetis_kl26_hvqfn_32_nxp_mkl26z128vfm4)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `kinetis_kl26` |
| 5 | `hvqfn_32` |
| 14 | `nxp` |
| 15 | `mkl26z128vfm4` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_kinetis_kl26_hvqfn_32_nxp_mkl26z128vfm4.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_kinetis_kl26_hvqfn_32_nxp_mkl26z128vfm4.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_kinetis_kl26_hvqfn_32_nxp_mkl26z128vfm4)



[Browse this category](../../navigation/electronic/ic/microcontroller/kinetis_kl26/hvqfn_32/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).