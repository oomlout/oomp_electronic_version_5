# Zhongjingyuan ZJY-6428TSWOG01 1.3 inch 64 &#x00D7; 128 white OLED with SH1107 and 13 solder fingers

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_3_inch/64_x_128_pixel/white/13_pin/zhongjingyuan/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`67SHJH`** or the three words **palm moral total**.






## Drawing and model handoff

- **assembly** — Check actual boost setpoint, panel revision, I2C CS state, reserved pads, fold and contact side before use. Absolute maximum is not operating guidance.
- **board evidence** — Pins 1/13 grounded vs NC. 2 named +12V vs 9 V nominal. 3 C6, 4/5/7 high for I2C, 6 R3 680K, 8 reset, 9 ADDR, 10 SCL, 11 SDA, 12 ground. No automatic assignment.
- **dimensions** — P. 5 panel 17.10 &#x00D7; 35.80 &#x00D7; 1.43, overall 47.10 mm. Flex tip 12.4 wide, fingers 0.35 &#x00D7; 1.80 at 0.70 pitch. Use 0.23 pixel pitch from active dimensions, not conflicting 0.17 detail.
- **land pattern** — FeatherWing OLED1 rear hand-solder lands 0.35 &#x00D7; 3.00, pitch 0.70, y 12.52. Two 1 mm holes at &#x00B1;5.2 and y 15.90. Check bend and 3.38 mm centre offset against 3.10 nominal flex.
- **marking** — No permanent front text established. Omit drawing labels, protective tab and lot marks.
- **model reference** — PDF p. 5 flat glass and holes. Film, COG, bonding stack, contact relief and bend radii simplified.
- **orientation** — Unfolded front, tail down, 1 left. Solder-side master, 1 right. Flip onto rear for front display.
- **package reference** — QT1107P11 flex. Host calls it QT1107P11A. White 64 &#x00D7; 128, landscape 128 &#x00D7; 64.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Zhongjingyuan Technology |
| OOMP ID | `electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01` |
| Type | Display |
| Package / style | oled |
| Outline | 17.1 &#x00D7; 47.1 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Display | 8.5 to 9.5 V, nominal 9 V external |
| Driver | SH1107, SPI or I2C |
| Iref max | 12.5 uA |
| Logic | 1.65 to 3.5 V |
| Operating temperature | -40 to +70 C |





## Engineering drawings


[![Zhongjingyuan ZJY-6428TSWOG01 1.3 inch 64 &#x00D7; 128 white OLED with SH1107 and 13 solder fingers A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 29.42 mm |
| Active Width | 14.7 mm |
| Flex Projection | 11.3 mm |
| Height | 1.43 mm |
| Hole Pitch | 10.4 mm |
| Lead Pitch | 0.7 mm |
| Length | 17.1 mm |
| Panel Height | 35.8 mm |
| Panel Width | 17.1 mm |
| Width | 47.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZJY-6428TSWOG01` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | VPP | power_in |
| 3 | VCOMH | output |
| 4 | VDD | power_in |
| 5 | IM1 | input |
| 6 | IREF | input |
| 7 | ~{CS} | input |
| 8 | ~{RES} | input |
| 9 | A0 | input |
| 10 | D0/SCL | bidirectional |
| 11 | D1/SDA | bidirectional |
| 12 | VSS | power_in |
| 13 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-128x64-oled-featherwing/downloads)



ZhongJY Ver A PDF pp. 1&#x2013;2 and 4&#x2013;8 via Adafruit SH1107 link. Use cover and revision order code, not drawing numbers QG-6428TSWOG01 and QG-2864TSWOG01.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_3_inch` |
| 5 | `64_x_128_pixel` |
| 6 | `white` |
| 7 | `13_pin` |
| 14 | `zhongjingyuan` |
| 15 | `zjy_6428tswog01` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_3_inch_64_x_128_pixel_white_13_pin_zhongjingyuan_zjy_6428tswog01)



[Browse this category](../../navigation/electronic/display/oled/1_3_inch/64_x_128_pixel/white/13_pin/zhongjingyuan/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).