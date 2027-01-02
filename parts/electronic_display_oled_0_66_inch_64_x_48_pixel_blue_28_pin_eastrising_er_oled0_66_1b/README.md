# EastRising ER-OLED0.66-1B 0.66 inch 64 &#x00D7; 48 blue SSD1306 OLED with solder tail

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/0_66_inch/64_x_48_pixel/blue/28_pin/eastrising/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`83LY4I`** or the three words **sort solve color**.






## Drawing and model handoff

- **assembly** — Hold all five. Listing claims 3.3 V single supply but VBAT table minimum is 3.5 V and at least one board ties VBAT to 3.3 V. Confirm with supplier. Check CS strap on I2C site, contact side, hole orientation, fold and soldering.
- **board evidence** — Rank 329. Five SSD1306-compatible pin maps. Two LCD-12019. SparkFun Micro OLED breakout is blue. Four sites place holes on opposite side of row, original Eagle states viewing face on bottom. Reject those placements for this footprint.
- **dimensions** — 18.46 &#x00D7; 18.10 &#x00D7; 1.45 mm glass. Flat overall length 27.90. Tail width 18.55. Finger centres span 17.55.
- **land pattern** — SparkFun solder termination, 0.35 &#x00D7; 2.0 mm lands. Two 0.80 NPTH 16.75 apart and 3.40 from row vs 3.35 drawing finger centre distance. Tail fingers 0.32 &#x00D7; 1.50.
- **marking** — Page 5 front face has no fixed legend. Omit diagram labels, removable film and flex production codes.
- **model reference** — Flat glass, polarizer, dark active area, amber flex and underside fingers. Illustrative neck, colour and layers. No fold or PCB clearance inferred.
- **orientation** — Page 5 viewing face up with tail below and pin 1 at left. Pads are on the underside. Footprint follows source with holes above row.
- **package reference** — Bare 28-way solder tail panel, not a socket. SSD1306 segment window 32&#x2013;95.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | EastRising |
| OOMP ID | `electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b` |
| Type | Display |
| Package / style | oled |
| Outline | 18.55 &#x00D7; 27.9 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Driver | SSD1306, 4-wire SPI, I2C or parallel |
| Supply voltage | VDD 1.65&#x2013;3.3 V, VBAT 3.5&#x2013;4.2 V with internal DC/DC, external VCC 8.5&#x2013;9.5 V per p. 11 |





## Engineering drawings


[![EastRising ER-OLED0.66-1B 0.66 inch 64 &#x00D7; 48 blue SSD1306 OLED with solder tail A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 10.06 mm |
| Active Width | 13.42 mm |
| Height | 1.45 mm |
| Lead Pitch | 0.65 mm |
| Length | 18.55 mm |
| Panel Height | 18.1 mm |
| Panel Width | 18.46 mm |
| Width | 27.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ER-OLED0.66-1B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC(GND) | passive |
| 2 | C2P | passive |
| 3 | C2N | passive |
| 4 | C1P | passive |
| 5 | C1N | passive |
| 6 | VBAT | power_in |
| 7 | VSS | power_in |
| 8 | VDD | power_in |
| 9 | BS1 | input |
| 10 | BS2 | input |
| 11 | ~{CS} | input |
| 12 | ~{RES} | input |
| 13 | D/C | input |
| 14 | R/W | input |
| 15 | E/RD | input |
| 16 | D0 | bidirectional |
| 17 | D1 | bidirectional |
| 18 | D2 | bidirectional |
| 19 | D3 | bidirectional |
| 20 | D4 | bidirectional |
| 21 | D5 | bidirectional |
| 22 | D6 | bidirectional |
| 23 | D7 | bidirectional |
| 24 | IREF | passive |
| 25 | VCOMH | passive |
| 26 | VCC | passive |
| 27 | VLSS | power_in |
| 28 | NC(GND) | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.buydisplay.com/serial-spi-i2c-0-66-inch-very-smalll-oled-display-module-64x48-ssd1306)



EastRising ER-OLED0.66-1 Rev 1.0. Blue order p. 2, outline p. 5, pin map pp. 5&#x2013;7, driver circuit pp. 8&#x2013;9, voltage table p. 11.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `0_66_inch` |
| 5 | `64_x_48_pixel` |
| 6 | `blue` |
| 7 | `28_pin` |
| 14 | `eastrising` |
| 15 | `er_oled0_66_1b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_0_66_inch_64_x_48_pixel_blue_28_pin_eastrising_er_oled0_66_1b)



[Browse this category](../../navigation/electronic/display/oled/0_66_inch/64_x_48_pixel/blue/28_pin/eastrising/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).