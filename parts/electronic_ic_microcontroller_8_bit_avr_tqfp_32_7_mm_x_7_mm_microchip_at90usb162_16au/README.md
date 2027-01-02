# Microchip AT90USB162-16AU USB AVR microcontroller TQFP-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr/tqfp_32_7_mm_x_7_mm/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7IK94V`** or the three words **scene utility dad**.






## Drawing and model handoff

- **assembly** — Hold board substitution. UCAP 27 goes to C1 10 &#x00B5;F and U$1 pin 2 on +3V3. P. 187 specifies 1 &#x00B5;F &#x00B1;10%. Check header loads, capacitance, HWB fuse and bootloader.
- **board evidence** — Adafruit USB LCD IC2 value AT90USB162 on ATMEGA32U2 symbol. 16 MHz crystal, 4/31/32 +5V, 3/28 grounded, 13 HWB low, 29/30 D+/D&#x2212; via R2/R1. Verify populated IC and firmware.
- **dimensions** — 7 &#x00D7; 7 body, 9 &#x00D7; 9 tip envelope. 1.00 nominal mould plus standoff. 1.20 maximum total.
- **land pattern** — 0.8 pitch. KiCad 1.475 &#x00D7; 0.55 at 8.325 centres vs host 1.27 &#x00D7; 0.508 at 8.5852. Review solder fillets.
- **marking** — Product marking table p. 294 and LCSC photograph show 90USB162 over 16AU. Omit logo and lot string.
- **model reference** — KiCad TQFP32 nominal. Index depth, font and finish illustrative.
- **orientation** — Package dimple near XTAL1 upper left with horizontal text per C618722.
- **package reference** — AU TQFP32, 32 perimeter leads without paddle. Exclude MU QFN.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_at90usb162_16au` |
| Type | IC |
| Package / style | tqfp 32 7 mm x 7 mm |
| Outline | 7.0 &#x00D7; 7.0 mm |
| Documented pins | 32 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 16 MHz from 4.5 V, 8 MHz from 2.7 V |
| Flash | 16 KB |
| Supply | 2.7 to 5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip AT90USB162-16AU USB AVR microcontroller TQFP-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.1 mm |
| Lead Pitch | 0.8 mm |
| Length | 7.0 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 9.0 mm |
| Width | 7.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AT90USB162-16AU` |
| JLCPCB | [`C618722`](https://jlcpcb.com/partdetail/C618722) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XTAL1 | input |
| 2 | PC0/XTAL2 | bidirectional |
| 3 | GND | power_in |
| 4 | VCC | power_in |
| 5 | PC2 | bidirectional |
| 6 | PD0 | bidirectional |
| 7 | PD1 | bidirectional |
| 8 | PD2 | bidirectional |
| 9 | PD3 | bidirectional |
| 10 | PD4 | bidirectional |
| 11 | PD5 | bidirectional |
| 12 | PD6 | bidirectional |
| 13 | ~{HWB}/PD7 | bidirectional |
| 14 | PB0 | bidirectional |
| 15 | PB1 | bidirectional |
| 16 | PB2 | bidirectional |
| 17 | PB3 | bidirectional |
| 18 | PB4 | bidirectional |
| 19 | PB5 | bidirectional |
| 20 | PB6 | bidirectional |
| 21 | PB7 | bidirectional |
| 22 | PC7 | bidirectional |
| 23 | PC6 | bidirectional |
| 24 | PC1/~{RESET} | bidirectional |
| 25 | PC5 | bidirectional |
| 26 | PC4 | bidirectional |
| 27 | UCAP | passive |
| 28 | UGND | power_in |
| 29 | D+ | bidirectional |
| 30 | D- | bidirectional |
| 31 | UVCC | power_in |
| 32 | AVCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Atmel 7707F pp. 1&#x2013;3, 187, 294 and 296. Microchip product AT90USB162. See LCSC C618722 photo in queue/301_600/evidence/526/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_at90usb162_16au)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_avr` |
| 5 | `tqfp_32_7_mm_x_7_mm` |
| 14 | `microchip` |
| 15 | `at90usb162_16au` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_at90usb162_16au.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_at90usb162_16au.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Tqfp-32 7x7mm p0.8mm** | — | [STEP](data/kicad_models/Package_QFP.3dshapes/TQFP-32_7x7mm_P0.8mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_at90usb162_16au)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr/tqfp_32_7_mm_x_7_mm/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).