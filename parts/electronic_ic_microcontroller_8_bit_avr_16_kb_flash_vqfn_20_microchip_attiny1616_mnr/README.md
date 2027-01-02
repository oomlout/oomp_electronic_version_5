# Microchip ATtiny1616-MNR 8-bit AVR microcontroller, 16 KB, VQFN-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr_16_kb_flash/vqfn_20/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`109JDX`** or the three words **border medal hurt**.






## Drawing and model handoff

- **assembly** — Check clock grade, bus voltage and firmware addressing, stencil clearance and ground pad fit. Tented or filled thermal vias if used.
- **board evidence** — Adafruit 5766 NeoDriver X1. Verify all ports against &#x00A7;4.3. PA2 to R2, PA5&#x2013;7 to A0&#x2013;2, PB1/PB0 SDA/SCL, PA0 UPDI, PA1 ACT. 3 and PAD grounded, 4 at 5 V. Ignore inherited ATtiny8x6 alternate names. No grade or reel in source.
- **dimensions** — 3 &#x00D7; 3, 0.80&#x2013;0.90 height, 0.035 nominal standoff. 0.20 &#x00D7; 0.40 leads on 0.40 pitch. EP 1.60&#x2013;1.80 square.
- **land pattern** — C04-23496A centres 3.00, lands 0.20 &#x00D7; 0.80, EP up to 1.8. KiCad centres 2.90, lands 0.20 &#x00D7; 0.80, EP 1.70. Original centres 2.80, 0.20 &#x00D7; 0.70 and EP 1.60. Review corner clearances.
- **marking** — T1616 first line on Adafruit 5766 X1 https://cdn-shop.adafruit.com/970x728/5766-04.jpg . Omit subsequent grade and trace fields. Index dot per C04-21496A.
- **model reference** — C04-21496A pp. 1&#x2013;2 nominal display model. KiCad VQFN STEP absent. Use 0.04 mm step and A4 0.125 mm. Corner terminations simplified. Lettering approximate.
- **orientation** — Pin one PA2 upper left. Adafruit X1 is R270 with index upper right. Rotate board photo counterclockwise to read.
- **package reference** — 20-pin VQFN U2B per KiCad drawing. MNR 20 MHz grade, exclude MFR and 20-pin SOIC. Ground centre per &#x00A7;4.3.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr` |
| Type | IC |
| Package / style | vqfn 20 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | AVR 8-bit up to 20 MHz |
| Flash kb | 16 |
| Sram kb | 2 |
| Supply | 1.8&#x2013;5.5 V, observe clock versus voltage limits |
| Temperature | -40 to +105 &#x00B0;C |





## Engineering drawings


[![Microchip ATtiny1616-MNR 8-bit AVR microcontroller, 16 KB, VQFN-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.7 mm |
| Exposed Pad Width | 1.7 mm |
| Height | 0.85 mm |
| Lead Length | 0.4 mm |
| Lead Pitch | 0.4 mm |
| Lead Width | 0.2 mm |
| Length | 3.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ATtiny1616-MNR` |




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
| 9 | PB5 | bidirectional |
| 10 | PB4 | bidirectional |
| 11 | PB3 | bidirectional |
| 12 | PB2 | bidirectional |
| 13 | PB1 | bidirectional |
| 14 | PB0 | bidirectional |
| 15 | PC0 | bidirectional |
| 16 | PC1 | bidirectional |
| 17 | PC2 | bidirectional |
| 18 | PC3 | bidirectional |
| 19 | ~{RESET}/PA0 | bidirectional |
| 20 | PA1 | bidirectional |
| 21 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/ATtiny1616)



Microchip package drawing C04-21496A and land pattern C04-23496A saved here. DS40002204A pp. 16, 566, 576 in queue/301_600/evidence/421/family.pdf. ATtiny1614/1616/1617 &#x00A7;4.3 https://onlinedocs.microchip.com/oxy/GUID-9175774B-9B45-45D7-A62D-28F07E411073-en-US-4/GUID-B1B200C2-C0D0-4D0D-89AF-E156FEC10A33.html and &#x00A7;38.1 https://onlinedocs.microchip.com/oxy/GUID-9175774B-9B45-45D7-A62D-28F07E411073-en-US-4/GUID-4A7F32AD-E9D5-4A3B-B291-07C4FD60A5E6.html





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `8_bit_avr_16_kb_flash` |
| 5 | `vqfn_20` |
| 14 | `microchip` |
| 15 | `attiny1616_mnr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr)



[Browse this category](../../navigation/electronic/ic/microcontroller/8_bit_avr_16_kb_flash/vqfn_20/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).