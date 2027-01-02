# Microchip PIC24FJ64GA002-I/SS 16-bit microcontroller, 64 KB, SSOP-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/16_bit_pic24_64_kb_flash/ssop_28/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9PMS8I`** or the three words **wedding dynamic bus**.






## Drawing and model handoff

- **assembly** — Verify grade, land widths, regulator bypass, oscillator settings and firmware peripheral mapping. Keep grounded RB2 and RB3 inputs. Never drive high.
- **board evidence** — SparkFun Bus Pirate v3.6a U3 IC-09426. 28 lands, 7.312 centres, 1.397 &#x00D7; 0.348. VDD 13/28 via 3V3 MIC5205, VSS 8/27. DISVREG 19 low, VCAP 20 N$3 C9 10 uF. VREGEN is RA0 GPIO. PGD/PGC on 4/5. 9&#x2013;12 TP0/CTS/RX/RTS and 14&#x2013;18 TX/CS/MISO/CLK/MOSI use configurable pins. 21/22 AUX1/PULLUPEN and 23&#x2013;26 ADC1&#x2013;4 on AN12&#x2013;9. Grade unspecified. https://www.sparkfun.com/bus-pirate-v3-6a.html
- **dimensions** — KiCad nominal 5.30 &#x00D7; 10.20 body, 7.80 span. C04-073B p. 254. Overall height 2.0 max, mould thickness 1.65&#x2013;1.85, width 5.00&#x2013;5.60, length 9.90&#x2013;10.50, span 7.40&#x2013;8.20.
- **land pattern** — DS39881E p. 255 C04-2073A. 0.65 pitch, 7.20 between rows, 1.75 &#x00D7; 0.45 max lands, 0.20 gap. Stock KiCad 1.90 long exceeds recommendation.
- **marking** — Show /SS only, illustrative package suffix per DS39881E p. 251. Example is 16 KB. Exact 64 KB first line unclear in SparkFun 12942-04.jpg. Omit it, logo and trace fields.
- **model reference** — KiCad SSOP-28 5.3 x 10.2, scale Z from 2.10 to 2.00 mm for display. No exposed pad.
- **orientation** — Pin 1 MCLR upper left, left row counts down. Dot lower left with lettering readable per p. 251.
- **package reference** — 28-lead SSOP (SS), no EP. Exclude /SO, /SP and QFN.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_16_bit_pic24_64_kb_flash_ssop_28_microchip_pic24fj64ga002_i_ss` |
| Type | IC |
| Package / style | ssop 28 |
| Outline | 7.8 &#x00D7; 10.2 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | PIC24F, up to 16 MIPS at 32 MHz |
| Flash kb | 64 |
| Sram kb | 8 |
| Supply | 2.0 to 3.6 V |
| Temperature | Industrial, -40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip PIC24FJ64GA002-I/SS 16-bit microcontroller, 64 KB, SSOP-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 5.3 mm |
| Body Width | 10.2 mm |
| Height | 2.0 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.8 mm |
| Width | 10.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC24FJ64GA002-I/SS` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{MCLR} | input |
| 2 | RA0/AN0 | bidirectional |
| 3 | RA1/AN1 | bidirectional |
| 4 | RB0/PGED1 | bidirectional |
| 5 | RB1/PGEC1 | bidirectional |
| 6 | RB2/SDA2 | bidirectional |
| 7 | RB3/SCL2 | bidirectional |
| 8 | VSS | power_in |
| 9 | RA2/OSCI | bidirectional |
| 10 | RA3/OSCO | bidirectional |
| 11 | RB4/SOSCI | bidirectional |
| 12 | RA4/SOSCO | bidirectional |
| 13 | VDD | power_in |
| 14 | RB5/PGED3 | bidirectional |
| 15 | RB6/PGEC3 | bidirectional |
| 16 | RB7/INT0 | bidirectional |
| 17 | RB8/SCL1 | bidirectional |
| 18 | RB9/SDA1 | bidirectional |
| 19 | DISVREG | input |
| 20 | VCAP/VDDCORE | passive |
| 21 | RB10/PGED2 | bidirectional |
| 22 | RB11/PGEC2 | bidirectional |
| 23 | RB12/AN12 | bidirectional |
| 24 | RB13/AN11 | bidirectional |
| 25 | RB14/AN10 | bidirectional |
| 26 | RB15/AN9 | bidirectional |
| 27 | VSS | power_in |
| 28 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/PIC24FJ64GA002)



Microchip DS39881E pp. 1&#x2013;2, 251, 254&#x2013;255. 28-lead SSOP. Example marking for 16 KB only. Exact order https://www.digikey.com/en/products/detail/microchip-technology/PIC24FJ64GA002-I-SS/1635680





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_16_bit_pic24_64_kb_flash_ssop_28_microchip_pic24fj64ga002_i_ss)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `16_bit_pic24_64_kb_flash` |
| 5 | `ssop_28` |
| 14 | `microchip` |
| 15 | `pic24fj64ga002_i_ss` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_16_bit_pic24_64_kb_flash_ssop_28_microchip_pic24fj64ga002_i_ss.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_16_bit_pic24_64_kb_flash_ssop_28_microchip_pic24fj64ga002_i_ss.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_16_bit_pic24_64_kb_flash_ssop_28_microchip_pic24fj64ga002_i_ss)



[Browse this category](../../navigation/electronic/ic/microcontroller/16_bit_pic24_64_kb_flash/ssop_28/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).