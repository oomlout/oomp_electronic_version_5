# SparkFun LCD-00255 black on green 16 &#x00D7; 2 character LCD, 5 V

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/lcd/16_x_2_character/green_backlight/16_pin/sparkfun/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4143OR`** or the three words **guard join crystal**.






## Drawing and model handoff

- **assembly** — Verify 4-bit firmware and read cycles before grounding DB0&#x2013;3. Confirm mounting insulation, screw diameter, header length, pin orientation, backlight and contrast.
- **board evidence** — Rank 940 SparkFun Serial LCD Kit U1 LCD-00255. 5 V, RS PD2, RW PD3, E PD4. DB4&#x2013;7 to PD5&#x2013;7 and PB0. DB0&#x2013;3 grounded. A via Q1, K to ground.
- **dimensions** — 80 &#x00D7; 36. Overall 13.5 max. Viewing area 64.5 &#x00D7; 16.4. Four &#x00D8;2.5 holes on 75 &#x00D7; 31.
- **land pattern** — WC1602A for pin and pattern only. Pitch 2.54, pin 1 at 8 from left and 2.5 from top. Carrier drills 1.2 vs source 1.016. Mounting holes 2.5 plated vs source 2.8 NPTH.
- **marking** — Blank front with unpowered glass per 00255-02. Exclude demonstration text, rear QC sticker, variable date and rear logo.
- **model reference** — Adapt Adafruit 398 geometry with single row, red PCB and estimated rear encapsulation per 00255-03. No soldered header.
- **orientation** — Looking at display, pin 1 upper left to 16 at right. KiCad origin pin 1. Check mounting face for backpack.
- **package reference** — LCD-00255 red PCB, LED backlight. GDM sheet 1 LED variant.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SparkFun |
| OOMP ID | `electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255` |
| Type | Display |
| Package / style | lcd |
| Outline | 80 &#x00D7; 36 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | GDM reference LED 4.2 V and 120 mA typical. Check installed module, jumper configuration and series resistor before driving. |
| Interface | HD44780 compatible parallel, 4 or 8 bits, VO contrast input. |
| Supply | 5 V version. GDM reference 4.7&#x2013;5.5 V, logic 1.5 mA typical, 4 mA maximum. |





## Engineering drawings


[![SparkFun LCD-00255 black on green 16 &#x00D7; 2 character LCD, 5 V A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 13.5 mm |
| Hole Diameter | 2.5 mm |
| Hole Spacing X | 75 mm |
| Hole Spacing Y | 31 mm |
| Length | 80 mm |
| Pitch | 2.54 mm |
| Width | 36 mm |
| Window Length | 64.5 mm |
| Window Width | 16.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LCD-00255` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VSS | power_in |
| 2 | VDD | power_in |
| 3 | VO | input |
| 4 | RS | input |
| 5 | R/W | input |
| 6 | E | input |
| 7 | DB0 | bidirectional |
| 8 | DB1 | bidirectional |
| 9 | DB2 | bidirectional |
| 10 | DB3 | bidirectional |
| 11 | DB4 | bidirectional |
| 12 | DB5 | bidirectional |
| 13 | DB6 | bidirectional |
| 14 | DB7 | bidirectional |
| 15 | A | passive |
| 16 | K | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/basic-16x2-character-lcd-black-on-green-5v.html)



SparkFun LCD-00255 links Xiamen Ocular GDM1602K sheet 1. Gallery 00255-03 shows ADM1602K-FSY-YBS. Use the SparkFun SKU, underlying module revision varies.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `lcd` |
| 4 | `16_x_2_character` |
| 5 | `green_backlight` |
| 6 | `16_pin` |
| 14 | `sparkfun` |
| 15 | `lcd_00255` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255.kicad_mod) |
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
| **Wc1602a** | — | [STEP](data/kicad_models/Display.3dshapes/WC1602A.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_lcd_16_x_2_character_green_backlight_16_pin_sparkfun_lcd_00255)



[Browse this category](../../navigation/electronic/display/lcd/16_x_2_character/green_backlight/16_pin/sparkfun/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).