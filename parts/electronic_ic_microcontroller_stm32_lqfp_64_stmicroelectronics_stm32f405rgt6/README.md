# ST STM32F405RGT6 Arm Cortex-M4F microcontroller, 1 MB flash, LQFP-64

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/stm32/lqfp_64/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3E67KN`** or the three words **finger sort device**.






## Drawing and model handoff

- **assembly** — Check VCAP_1 and VCAP_2 stabilisation capacitors, analog supply filtering, VBAT, boot straps, bypassing, clock and SWD access.
- **board evidence** — Guide 67. All 64 names agree after normalising VCAP suffix separators and alternate functions. Generic STM32F405R at 5.70 offsets has no density confirmation. Two RGT6 layouts use 0.22 &#x00D7; 1 lands, pin 1 lower left. One leaves VBAT open. Review backup supply.
- **dimensions** — 10 mm square mould, 12 mm overall, 0.50 pitch. Maximum height 1.60 mm.
- **land pattern** — KiCad 1.55 &#x00D7; 0.30 at 5.675 offsets. ST figure 78 uses 1.20 &#x00D7; 0.30 at 5.75 offsets. Check heel and toe overlap.
- **marking** — STM32F405 above RGT6 from C15742 photo https://rs.jlcpcb.com/smt-static/inner/image/component/8821090541933289472-C15742-%25E7%2599%25BD.jpg. Preserve line break. Omit branding, production and revision codes. PDF p. 39 is pin orientation evidence only.
- **model reference** — KiCad 10 &#x00D7; 10 LQFP-64. 12 mm total span and 1.5 mm height, generic mould detail and centred legends.
- **orientation** — KiCad top view with VBAT pin 1 upper left. The small index is lower left with text upright. Rotate text clockwise 90&#x00B0; for the model.
- **package reference** — R 64 pins, G 1 MiB flash, T LQFP, 6 industrial. No EP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_microcontroller_stm32_lqfp_64_stmicroelectronics_stm32f405rgt6` |
| Type | IC |
| Package / style | lqfp 64 |
| Outline | 12.0 &#x00D7; 12.0 mm |
| Documented pins | 64 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Cpu | Arm Cortex-M4 with FPU up to 168 MHz |
| Flash | 1024 KiB |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C ambient |
| Sram | 192 KiB including 64 KiB CCM, plus 4 KiB backup |
| Supply voltage | 1.8 to 3.6 V with internal reset active, check voltage scaling and peripheral restrictions |





## Engineering drawings


[![ST STM32F405RGT6 Arm Cortex-M4F microcontroller, 1 MB flash, LQFP-64 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 10.0 mm |
| Body Width | 10.0 mm |
| Height | 1.5 mm |
| Lead Pitch | 0.5 mm |
| Length | 12.0 mm |
| Maximum Height | 1.6 mm |
| Width | 12.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STM32F405RGT6` |
| JLCPCB | [`C15742`](https://jlcpcb.com/partdetail/C15742) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VBAT | power_in |
| 2 | PC13 | bidirectional |
| 3 | PC14 | bidirectional |
| 4 | PC15 | bidirectional |
| 5 | PH0 | bidirectional |
| 6 | PH1 | bidirectional |
| 7 | NRST | input |
| 8 | PC0 | bidirectional |
| 9 | PC1 | bidirectional |
| 10 | PC2 | bidirectional |
| 11 | PC3 | bidirectional |
| 12 | VSSA | power_in |
| 13 | VDDA | power_in |
| 14 | PA0 | bidirectional |
| 15 | PA1 | bidirectional |
| 16 | PA2 | bidirectional |
| 17 | PA3 | bidirectional |
| 18 | VSS | power_in |
| 19 | VDD | power_in |
| 20 | PA4 | bidirectional |
| 21 | PA5 | bidirectional |
| 22 | PA6 | bidirectional |
| 23 | PA7 | bidirectional |
| 24 | PC4 | bidirectional |
| 25 | PC5 | bidirectional |
| 26 | PB0 | bidirectional |
| 27 | PB1 | bidirectional |
| 28 | PB2 | bidirectional |
| 29 | PB10 | bidirectional |
| 30 | PB11 | bidirectional |
| 31 | VCAP_1 | passive |
| 32 | VDD | power_in |
| 33 | PB12 | bidirectional |
| 34 | PB13 | bidirectional |
| 35 | PB14 | bidirectional |
| 36 | PB15 | bidirectional |
| 37 | PC6 | bidirectional |
| 38 | PC7 | bidirectional |
| 39 | PC8 | bidirectional |
| 40 | PC9 | bidirectional |
| 41 | PA8 | bidirectional |
| 42 | PA9 | bidirectional |
| 43 | PA10 | bidirectional |
| 44 | PA11 | bidirectional |
| 45 | PA12 | bidirectional |
| 46 | PA13 | bidirectional |
| 47 | VCAP_2 | passive |
| 48 | VDD | power_in |
| 49 | PA14 | bidirectional |
| 50 | PA15 | bidirectional |
| 51 | PC10 | bidirectional |
| 52 | PC11 | bidirectional |
| 53 | PC12 | bidirectional |
| 54 | PD2 | bidirectional |
| 55 | PB3 | bidirectional |
| 56 | PB4 | bidirectional |
| 57 | PB5 | bidirectional |
| 58 | PB6 | bidirectional |
| 59 | PB7 | bidirectional |
| 60 | BOOT0 | input |
| 61 | PB8 | bidirectional |
| 62 | PB9 | bidirectional |
| 63 | VSS | power_in |
| 64 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DocID022152 Rev 4 June 2013. LQFP64 pin map p. 39, pin functions table 7, supply and VCAP pp. 77&#x2013;79, outline pp. 160&#x2013;161, order p. 170.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_stm32_lqfp_64_stmicroelectronics_stm32f405rgt6)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `stm32` |
| 5 | `lqfp_64` |
| 14 | `stmicroelectronics` |
| 15 | `stm32f405rgt6` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_stm32_lqfp_64_stmicroelectronics_stm32f405rgt6.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_stm32_lqfp_64_stmicroelectronics_stm32f405rgt6.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_stm32_lqfp_64_stmicroelectronics_stm32f405rgt6)



[Browse this category](../../navigation/electronic/ic/microcontroller/stm32/lqfp_64/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).