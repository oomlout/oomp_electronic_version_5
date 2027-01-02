# Xinjing XJ0.9TFT-13PIN 0.9 inch 80 &#x00D7; 160 SPI TFT LCD with 13-way solder flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/0_9_inch/80_x_160_pixel/13_pin/xinjing/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`43OE9Z`** or the three words **hard bamboo enroll**.






## Drawing and model handoff

- **assembly** — Resolve pin 4, supply voltage, logic levels and current limiting. Adafruit initialization changed January 2023. Identify actual revision before using firmware or hardware.
- **board evidence** — Rank 387. Both boards match terminal order with pad 4 open. Original MR90 confirmed on one. Source has paste. 3.3 V at 10 and 11 exceeds p. 5 recommended 3.0 V maximum. No direct assignment.
- **dimensions** — Panel 15.40 &#x00D7; 27.00 &#x00D7; 1.90 mm. Flat flex extends 12.50 mm, 15.00 wide at end. Two &#x00D8;0.80 flex holes 12.60 apart.
- **land pattern** — Board-derived row 10 mm above bottom edge, 13 lands 0.40 &#x00D7; 1.20 mm on 0.80 pitch. Hand solder, paste suppressed here. No locating pegs. Confirm fold and heel clearance.
- **marking** — Display off. No fixed text specified in outline. Omit diagram labels, protective film and unknown flex codes.
- **model reference** — Unfolded panel per PDF p. 3. Neck shape, front contact length and frame stack illustrative. Excludes film. Folded envelope requires physical review.
- **orientation** — Front, tail below, pin 1 on left. Flip footprint for rear assembly. Validate cable fold, exposed contact side and clearance on sample.
- **package reference** — Bare LCD with 13 solder fingers. PDF p. 2 calls it 0.9 inch. Adafruit sells the breakout as 0.96 inch. Do not infer a later revision from that size.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Shenzhen Xinjing Technology |
| OOMP ID | `electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin` |
| Type | Display |
| Package / style | tft |
| Outline | 15.4 &#x00D7; 39.5 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Vf 3.0 V typical at 20 mA. Limit current. |
| Driver | ST7735S, 4-wire serial |
| Supply voltage | VCC 2.6&#x2013;3.0 V, 2.8 V nominal |
| Temperature | -20 to +70 &#x00B0;C |





## Engineering drawings


[![Xinjing XJ0.9TFT-13PIN 0.9 inch 80 &#x00D7; 160 SPI TFT LCD with 13-way solder flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 20.16 mm |
| Active Width | 11.52 mm |
| Height | 1.9 mm |
| Lead Pitch | 0.8 mm |
| Length | 15.4 mm |
| Panel Height | 27 mm |
| Panel Width | 15.4 mm |
| Width | 39.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `XJ0.9TFT-13PIN` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | LEDA | passive |
| 3 | LEDK | passive |
| 4 | NC_or_LEDK2 | passive |
| 5 | GND | power_in |
| 6 | ~{RESET} | input |
| 7 | D/C | input |
| 8 | SDA | bidirectional |
| 9 | SCK | input |
| 10 | VDD | power_in |
| 11 | VDD | power_in |
| 12 | ~{CS} | input |
| 13 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-mini-tft-0-dot-96-inch-180x60-breakout/downloads)



Shenzhen Xinjing XJ0.9TFT-13PIN via Adafruit Mini TFT downloads. PDF pp. 1&#x2013;3 outline, 5&#x2013;6 supply and LED, 10 terminals. Pin 4 NC on drawing but LEDK2 in interface table. Leave isolated and confirm before use.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `0_9_inch` |
| 5 | `80_x_160_pixel` |
| 6 | `13_pin` |
| 14 | `xinjing` |
| 15 | `xj0_9tft_13pin` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_0_9_inch_80_x_160_pixel_13_pin_xinjing_xj0_9tft_13pin)



[Browse this category](../../navigation/electronic/display/tft/0_9_inch/80_x_160_pixel/13_pin/xinjing/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).