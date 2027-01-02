# Zhongjingyuan ZJY128R-IG01 1.28 inch round 240 &#x00D7; 240 SPI TFT with twelve solder fingers

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_28_inch/240_x_240_pixel/round/12_pin/zhongjingyuan/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2IDSQE`** or the three words **doctor security nation**.






## Drawing and model handoff

- **assembly** — Confirm ordered panel, LED current limit, contact side, bend, mounting and clearance. Page 4 shows 0.5 mm maximum local protrusion folded.
- **board evidence** — Adafruit 6178 DISP1. Pins and nets agree including grounds 1,5,6,12 and 3V3 pins 3 and 4. Flex drill pitch and row agree. LED current differs.
- **dimensions** — 35.6 &#x00D7; 38.1 &#x00D7; 1.5 mm. 32.4 circular active area. Unfolded flex 12.24 projection, 11.4 terminal width and 0.13 stack. Front fingers 2.0, rear 1.7 mm.
- **land pattern** — Board-derived wrap-under 12 lands 0.40 &#x00D7; 2.00 at 0.70 pitch, row 9.50 below active centre. Two 1 mm tooling holes at &#x00B1;5,13.5. No paste. Rectangular envelope covers lower ledge. Confirm fold allowance and alignment before use.
- **marking** — Unpowered display. No fixed flex legend verified. Omit photo codes, fixture graphics and protective film.
- **model reference** — P4 front. Nominal circle, lower ledge and flex. Neck, tab taper and optical layers estimated. Flex shown flat.
- **orientation** — Front glass toward viewer, unfolded flex down, pin 1 right. Fold behind glass. Two 1 mm locating holes spaced 10 mm.
- **package reference** — Bare round panel with 12 solder fingers. Do not assume Adafruit or Elecrow inventory revision.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Zhongjingyuan Technology |
| OOMP ID | `electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01` |
| Type | Display |
| Package / style | tft |
| Outline | 35.6 &#x00D7; 50.34 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Two parallel LEDs, 2.9&#x2013;3.1 V, 40 mA typical, 60 mA maximum per p6 |
| Driver | GC9A01, four-wire SPI |
| Supply | VDD 2.5&#x2013;3.3 V, VDDIO 1.65&#x2013;3.3 V. Only common VDD exposed in p5 table. |
| Temperature | -20 to +70 C |





## Engineering drawings


[![Zhongjingyuan ZJY128R-IG01 1.28 inch round 240 &#x00D7; 240 SPI TFT with twelve solder fingers A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Diameter | 32.4 mm |
| Flex Projection | 12.24 mm |
| Height | 1.5 mm |
| Length | 35.6 mm |
| Panel Height | 38.1 mm |
| Panel Width | 35.6 mm |
| Pitch | 0.7 mm |
| Width | 50.34 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZJY128R-IG01` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | LEDK | passive |
| 3 | LEDA | passive |
| 4 | VDD | power_in |
| 5 | GND | power_in |
| 6 | GND | power_in |
| 7 | D/C | input |
| 8 | ~{CS} | input |
| 9 | SCL | input |
| 10 | SDA | bidirectional |
| 11 | ~{RESET} | input |
| 12 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.elecrow.com/1-28-inch-round-lcd-module-gc9a01-240x240-lcd-display.html)



Zhongjingyuan ZJY128R-IG01 PDF cover and p4 title block rev A 20190710, terminals pp4&#x2013;5 and ratings p6. P3 prose LH128R-IG01 conflicts. Elecrow DIS12824L lists 13 pins. Both drawings and pin table show 12. Adafruit 6178 original drawing queue/301_600/evidence/494/source_photo.png agrees with pinout but lists 20 mA. Verify actual supply.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_28_inch` |
| 5 | `240_x_240_pixel` |
| 6 | `round` |
| 7 | `12_pin` |
| 14 | `zhongjingyuan` |
| 15 | `zjy128r_ig01` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_28_inch_240_x_240_pixel_round_12_pin_zhongjingyuan_zjy128r_ig01)



[Browse this category](../../navigation/electronic/display/tft/1_28_inch/240_x_240_pixel/round/12_pin/zhongjingyuan/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).