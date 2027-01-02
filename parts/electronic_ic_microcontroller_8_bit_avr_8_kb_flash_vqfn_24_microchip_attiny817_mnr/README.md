# Microchip ATtiny817-MNR 8-bit AVR microcontroller, 8 KB, VQFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr_8_kb_flash/vqfn_24/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`66N07O`** or the three words **oyster zero trophy**.






## Drawing and model handoff

- **assembly** — Verify firmware and exact MCU at each site, decoupling, speed versus VCC, bus pull-ups and UPDI access. Review reduced legacy EP coverage, solder paste and grounding before substitution.
- **board evidence** — ATtiny8x7 breakout, quad rotary encoder, arcade button 1x4 and NeoSlider share 3 GND, 4 VCC, 15 SDA, 16 SCL, 23 UPDI, THERM GND. Confirmed port order. Legacy lands 0.28 &#x00D7; 0.80 on 4.00 centres, THERM only 1.778 square.
- **dimensions** — 4 &#x00D7; 4 mm, 0.85 nominal height (0.80&#x2013;0.90). Leads 0.25 &#x00D7; 0.40 on 0.50. Exposed pad 2.60 nominal, 2.45&#x2013;2.75 allowed.
- **land pattern** — Microchip p. 574 lands 0.30 &#x00D7; 0.85 on 4.00 centres, centre up to 2.75. KiCad 0.25 &#x00D7; 0.825 on 3.875 centres, EP 2.60. Verify stencil before use.
- **marking** — AT817 below the logo in Adafruit 5233-07, rotated 90 degrees counterclockwise to place the index at upper left. Keep AT817 only. Omit logo, country, date and lot rows. Grade not marked by this line.
- **model reference** — KiCad QFN-24, index at (&#x2212;1.40, +1.40), leads 0.25 &#x00D7; 0.40 and 2.45 square metal underside at lower tolerance. Scale only Z from 0.77 to 0.85 mm. EP corner treatment illustrative.
- **orientation** — Pin 1 PA2 at upper left of left edge. Pin 4 VDD is KiCad VCC. Reset and UPDI share PA0 pin 23. Tie centre 25 to ground per p. 18.
- **package reference** — VQFN-24 RLB (legacy ZHA). MNR reel grade per p. 560. Adafruit 5233 identifies ATtiny817. ATTINY8X7-MU is a family label and cannot prove grade or packing on any board.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_24_microchip_attiny817_mnr` |
| Type | IC |
| Package / style | vqfn 24 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | 8-bit AVR up to 20 MHz |
| Flash kb | 8 |
| Sram bytes | 512 |
| Supply | 1.8&#x2013;5.5 V, observe clock versus voltage limits |
| Temperature | &#x2212;40 to +105 &#x00B0;C |





## Engineering drawings


[![Microchip ATtiny817-MNR 8-bit AVR microcontroller, 8 KB, VQFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.6 mm |
| Exposed Pad Width | 2.6 mm |
| Height | 0.85 mm |
| Lead Length | 0.4 mm |
| Lead Pitch | 0.5 mm |
| Lead Width | 0.25 mm |
| Length | 4.0 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATtiny817-MNR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | PA2 | bidirectional |
| 2 | PA3 | bidirectional |
| 3 | GND | power_in |
| 4 | VCC | power_in |
| 5 | PA4 | bidirectional |
| 6 | PA5 | bidirectional |
| 7 | PA6 | bidirectional |
| 8 | PA7 | bidirectional |
| 9 | PB7 | bidirectional |
| 10 | PB6 | bidirectional |
| 11 | PB5 | bidirectional |
| 12 | PB4 | bidirectional |
| 13 | PB3 | bidirectional |
| 14 | PB2 | bidirectional |
| 15 | PB1 | bidirectional |
| 16 | PB0 | bidirectional |
| 17 | PC0 | bidirectional |
| 18 | PC1 | bidirectional |
| 19 | PC2 | bidirectional |
| 20 | PC3 | bidirectional |
| 21 | PC4 | bidirectional |
| 22 | PC5 | bidirectional |
| 23 | ~{RESET}/PA0 | bidirectional |
| 24 | PA1 | bidirectional |
| 25 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/attiny817)



Microchip DS40002288A pp. 18, 560&#x2013;561 and 572&#x2013;574. Adafruit 5233 board photograph reference.jpg and DigiKey 6555817 representative underside photo.jpg under queue/601_1100/evidence/636/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_24_microchip_attiny817_mnr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_avr_8_kb_flash` |
| 5 | `vqfn_24` |
| 14 | `microchip` |
| 15 | `attiny817_mnr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_24_microchip_attiny817_mnr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_24_microchip_attiny817_mnr.kicad_mod) |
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
| **Qfn-24-1ep 4x4mm p0.5mm ep2.6x2.6mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_24_microchip_attiny817_mnr)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr_8_kb_flash/vqfn_24/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).