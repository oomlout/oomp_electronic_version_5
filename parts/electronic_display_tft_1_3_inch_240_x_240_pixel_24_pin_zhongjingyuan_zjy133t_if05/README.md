# Zhongjingyuan ZJY133T-IF05 1.3 inch 240 x 240 TFT with 24-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_3_inch/240_x_240_pixel/24_pin/zhongjingyuan/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5PQ08K`** or the three words **mystery point bone**.






## Drawing and model handoff

- **assembly** — Check socket, contact face, backlight drive, flex fold, enclosure and controller revision. Leave sites unassigned.
- **board evidence** — Rank 332. All five strap 6 high, ground 11 and DB0 through DB7, leave 22 open. Two route TE, three open. Source schematic skips NC 22. No confirmed manufacturer order.
- **dimensions** — 26.16 x 29.22 x 1.50 max panel, 14.93 mm flex extension, 23.40 square active area. P. 5.
- **land pattern** — Schematic interface only. Source PCB pads belong to socket, 24 x 0.28 by 1.25 at 0.50 pitch and two 2.30 by 3.10 retainers at 14.84 pitch offset 1.656. Verify independently.
- **marking** — P. 5 shows no fixed front legend. Omit protective film and schematic callouts. Rear printing unknown.
- **model reference** — P. 5 unfolded panel. Approximate flex shoulder, holes, layer profile and colours. No socket.
- **orientation** — Facing display with unfolded flex down, pin 1 at right. 6 high selects SPI. 9 SCLK, 10 DC and 12 MOSI. 21 TE optional and 22 NC.
- **package reference** — Panel with 24-way flex. Use a separate bottom-contact 0.50 mm socket. Adafruit suggests SFV24R-2STE1HLF.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Zhongjingyuan Technology |
| OOMP ID | `electronic_display_tft_1_3_inch_240_x_240_pixel_24_pin_zhongjingyuan_zjy133t_if05` |
| Type | Display |
| Package / style | tft |
| Outline | 26.16 &#x00D7; 44.15 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Two parallel white LEDs, 2.8 to 3 V, 30 to 40 mA |
| Display | 240 x 240 normally black, 4-wire SPI or 8-bit parallel |
| Operating temperature | -20 to +70 C |
| Vdd | 2.5 to 3.3 V per p.6, p.7 lists 2.4 V minimum |
| Vddio | 1.65 to 3.3 V |





## Engineering drawings


[![Zhongjingyuan ZJY133T-IF05 1.3 inch 240 x 240 TFT with 24-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 23.4 mm |
| Active Width | 23.4 mm |
| Finger Length | 3.0 mm |
| Finger Width | 0.3 mm |
| Flex Width | 12.5 mm |
| Height | 1.5 mm |
| Length | 26.16 mm |
| Panel Length | 29.22 mm |
| Pitch | 0.5 mm |
| Tail Thickness | 0.3 mm |
| Width | 44.15 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZJY133T-IF05` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LEDA | passive |
| 2 | LEDK | passive |
| 3 | GND | power_in |
| 4 | VDD | power_in |
| 5 | VDDIO | power_in |
| 6 | IM1/2 | input |
| 7 | ~{RESET} | input |
| 8 | ~{CS} | input |
| 9 | DC/SCLK | input |
| 10 | WR/DC | input |
| 11 | RD | input |
| 12 | SDA | bidirectional |
| 13 | DB0 | bidirectional |
| 14 | DB1 | bidirectional |
| 15 | DB2 | bidirectional |
| 16 | DB3 | bidirectional |
| 17 | DB4 | bidirectional |
| 18 | DB5 | bidirectional |
| 19 | DB6 | bidirectional |
| 20 | DB7 | bidirectional |
| 21 | TE | output |
| 22 | NC | no_connect |
| 23 | GND | power_in |
| 24 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/4520)



Adafruit 4520 linked Rev B. Cover ZJY133T-IF05, p.4 LH133T-IF05 with ST7789VW, p.5 Limito drawing LH133T-IF05 with ST7789V. Confirm suffix and driver with supplier before ordering.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_3_inch_240_x_240_pixel_24_pin_zhongjingyuan_zjy133t_if05)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_3_inch` |
| 5 | `240_x_240_pixel` |
| 6 | `24_pin` |
| 14 | `zhongjingyuan` |
| 15 | `zjy133t_if05` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_1_3_inch_240_x_240_pixel_24_pin_zhongjingyuan_zjy133t_if05.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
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
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_3_inch_240_x_240_pixel_24_pin_zhongjingyuan_zjy133t_if05)



[Browse this category](../../navigation/electronic/display/tft/1_3_inch/240_x_240_pixel/24_pin/zhongjingyuan/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).