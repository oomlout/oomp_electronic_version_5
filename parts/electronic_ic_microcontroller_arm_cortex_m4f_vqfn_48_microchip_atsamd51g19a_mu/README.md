# Microchip ATSAMD51G19A-MU Arm Cortex-M4F microcontroller, 512 KB, VQFN-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4f/vqfn_48/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3N6XMP`** or the three words **frost conduct mimic**.






## Drawing and model handoff

- **assembly** — Confirm MCU density, bootloader, analogue rails, core regulator topology, USB and SWD routing. Review pad rotation, reduced EP coverage, stencil and via treatment before substitution.
- **board evidence** — ItsyBitsy M4 IC2, MONSTER M4SK IC3 and NeoTrellis M4 IC4 have matching port order, USB 33/34 and SWD 45/46. Legacy pin 1 bottom left on bottom row. Lands 0.25 &#x00D7; 0.75 on 6.95 centres, grounded THERMAL 4.7 square maps to EP 49. NeoTrellis uses VSS and AVDD at 5/6.
- **dimensions** — Microchip C04-21425 Rev A. 7 &#x00D7; 7 mm, height 0.80&#x2013;0.90, leads 0.25 &#x00D7; 0.40 on 0.50 mm, 5.15 square exposed pad.
- **land pattern** — Microchip C04-23425 recommends 0.30 &#x00D7; 0.90 on 6.90 centres. KiCad uses 0.25 &#x00D7; 0.875 on 6.875 centres. Both use a 5.15 square EP.
- **marking** — LCSC C1337776 shows ATSAMD51G over 19A-U with index upper left. Omit logos, country and production lines per p. 1938.
- **model reference** — KiCad QFN-48 STEP, 7 mm body, 0.5 pitch and nominal 5.15 square EP. Adjust Z alone from 0.77 to 0.85 mm. Index and underside illustrative.
- **orientation** — Figure 4-1. Top view PA00 pin 1 on left near upper corner, 40 RESETN, 41 VDDCORE, 43 VSW. Ground EP 49 per recommendation. No internal EP connection.
- **package reference** — VQFN-48 T3B (ZLG), grade U, matte tin, tray. All three boards specify the G family only. Confirm 512 KB density and grade before ordering.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_arm_cortex_m4f_vqfn_48_microchip_atsamd51g19a_mu` |
| Type | IC |
| Package / style | vqfn 48 |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | Arm Cortex-M4F up to 120 MHz |
| Flash kb | 512 |
| Sram kb | 192 |
| Supply | 1.71&#x2013;3.63 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip ATSAMD51G19A-MU Arm Cortex-M4F microcontroller, 512 KB, VQFN-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 5.15 mm |
| Exposed Pad Width | 5.15 mm |
| Height | 0.85 mm |
| Lead Length | 0.4 mm |
| Lead Pitch | 0.5 mm |
| Lead Width | 0.25 mm |
| Length | 7.0 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATSAMD51G19A-MU` |
| JLCPCB | [`C1337776`](https://jlcpcb.com/partdetail/C1337776) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PA00 | bidirectional |
| 2 | PA01 | bidirectional |
| 3 | PA02 | bidirectional |
| 4 | PA03 | bidirectional |
| 5 | GNDANA | power_in |
| 6 | VDDANA | power_in |
| 7 | PB08 | bidirectional |
| 8 | PB09 | bidirectional |
| 9 | PA04 | bidirectional |
| 10 | PA05 | bidirectional |
| 11 | PA06 | bidirectional |
| 12 | PA07 | bidirectional |
| 13 | PA08 | bidirectional |
| 14 | PA09 | bidirectional |
| 15 | PA10 | bidirectional |
| 16 | PA11 | bidirectional |
| 17 | VDDIO | power_in |
| 18 | GND | power_in |
| 19 | PB10 | bidirectional |
| 20 | PB11 | bidirectional |
| 21 | PA12 | bidirectional |
| 22 | PA13 | bidirectional |
| 23 | PA14 | bidirectional |
| 24 | PA15 | bidirectional |
| 25 | PA16 | bidirectional |
| 26 | PA17 | bidirectional |
| 27 | PA18 | bidirectional |
| 28 | PA19 | bidirectional |
| 29 | PA20 | bidirectional |
| 30 | PA21 | bidirectional |
| 31 | PA22 | bidirectional |
| 32 | PA23 | bidirectional |
| 33 | PA24 | bidirectional |
| 34 | PA25 | bidirectional |
| 35 | GND | power_in |
| 36 | VDDIO | power_in |
| 37 | PB22 | bidirectional |
| 38 | PB23 | bidirectional |
| 39 | PA27 | bidirectional |
| 40 | ~{RESET} | input |
| 41 | VDDCORE | power_out |
| 42 | GND | power_in |
| 43 | VSW | power_out |
| 44 | VDDIO | power_in |
| 45 | PA30 | bidirectional |
| 46 | PA31 | bidirectional |
| 47 | PB02 | bidirectional |
| 48 | PB03 | bidirectional |
| 49 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS60001507N pp. 1, 18&#x2013;19, 21, 1938 and 1940&#x2013;1942. See LCSC C1337776 top photograph in queue/601_1100/evidence/655/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_arm_cortex_m4f_vqfn_48_microchip_atsamd51g19a_mu)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `arm_cortex_m4f` |
| 5 | `vqfn_48` |
| 14 | `microchip` |
| 15 | `atsamd51g19a_mu` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_arm_cortex_m4f_vqfn_48_microchip_atsamd51g19a_mu.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_arm_cortex_m4f_vqfn_48_microchip_atsamd51g19a_mu.kicad_mod) |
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
| **Qfn-48-1ep 7x7mm p0.5mm ep5.15x5.15mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-48-1EP_7x7mm_P0.5mm_EP5.15x5.15mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_arm_cortex_m4f_vqfn_48_microchip_atsamd51g19a_mu)



[Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4f/vqfn_48/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).