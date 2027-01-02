# Ebyte E19-915M30S 915 MHz SX1276 LoRa radio module, 1 W, SPI

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/lora/915_mhz/ebyte/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9EM4WE`** or the three words **valve loyal devote**.






## Drawing and model handoff

- **assembly** — Verify region, 3.3 V interface, regulated supply headroom, RF switch truth table and antenna routing. Confirm the 50 ohm path and whether IPX or land 19 is populated.
- **board evidence** — Rank 100. Mirroring back to front verifies all 22 centres on each board. U4 IC-14076 is 915MHZ. Exclude U4 IC-16573 (868MHZ), despite identical value and layout. 5 V on 11, ANT19 and TXEN16 RXEN17.
- **dimensions** — 25 &#x00D7; 40 &#x00D7; 4.85 mm, 2.54 mm pitch along the two sides. ANT19 inset 5.5 mm from left edge.
- **land pattern** — Manual p. 6 side and lower contacts. 2.5 &#x00D7; 1.5 mm lands per SparkFun, lower row rotated to follow bottom lands. Confirm stencil independently as both original boards omit paste and have transverse bottom lands.
- **marking** — SparkFun 18572 image 3 https://www.sparkfun.com/media/catalog/product/1/8/18572-LoRa_1W_Breakout_-_915M30S-04.jpg shows E19 915M30S, EBYTE, Manufacturer: EBYTE and FCC ID: 2ALPH-E19. Turn 90 degrees clockwise for IPX at lower left. Simplified placement. Omit serial, QR and compliance marks.
- **model reference** — Manual p. 6 and breakout photo. Shield, PCB thickness, RF jack, colours and gold cutaways approximate. Small routing passives omitted.
- **orientation** — Manual p. 6 top view. IPX lower left, pin 1 lowest on right side. ANT19 leftmost on bottom edge.
- **package reference** — Shielded SMD 915 MHz module with 22 castellations and IPX position.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Ebyte |
| OOMP ID | `electronic_module_lora_915_mhz_ebyte_e19_915m30s` |
| Type | Module |
| Package / style | lora |
| Outline | 25.0 &#x00D7; 40.0 mm |
| Documented pins | 22 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency range | 900 to 931 MHz |
| Interface | SPI up to 10 Mbps |
| Logic | 3.3 V, avoid 5 V logic |
| Operating temperature | -40 to 85 &#x00B0;C |
| Supply voltage | Use 5 V nominal. Pin table specifies 4.75 to 5.5 V, section 2.2 lists 3.3 to 5.5 V and requires at least 5 V for full output. |
| Transmit | Up to 30 dBm, 630 mA instantaneous typical |





## Engineering drawings


[![Ebyte E19-915M30S 915 MHz SX1276 LoRa radio module, 1 W, SPI A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 4.85 mm |
| Length | 25.0 mm |
| Terminal Pitch | 2.54 mm |
| Width | 40.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `E19-915M30S` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | DIO5 | bidirectional |
| 3 | DIO4 | bidirectional |
| 4 | DIO3 | bidirectional |
| 5 | DIO2 | bidirectional |
| 6 | DIO1 | bidirectional |
| 7 | DIO0 | bidirectional |
| 8 | RST | input |
| 9 | GND | power_in |
| 10 | GND | power_in |
| 11 | VCC | power_in |
| 12 | SCK | input |
| 13 | MISO | output |
| 14 | MOSI | input |
| 15 | NSS | input |
| 16 | TXEN | input |
| 17 | RXEN | input |
| 18 | GND | power_in |
| 19 | ANT | passive |
| 20 | GND | power_in |
| 21 | GND | power_in |
| 22 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/lora-1w-breakout-915m30s.html)



Chengdu Ebyte E19-915M30S User Manual. PDF pp. 5&#x2013;7 operating limits, top and bottom views, contacts and pin definitions. See SparkFun 18572 gallery image 3 for actual can.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_lora_915_mhz_ebyte_e19_915m30s)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `lora` |
| 4 | `915_mhz` |
| 14 | `ebyte` |
| 15 | `e19_915m30s` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_lora_915_mhz_ebyte_e19_915m30s.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_lora_915_mhz_ebyte_e19_915m30s.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_lora_915_mhz_ebyte_e19_915m30s)



[Browse this category](../../navigation/electronic/module/lora/915_mhz/ebyte/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).