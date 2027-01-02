# QC032TM50TP 3.2 inch 240 x 320 resistive touch TFT with 50-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/3_2_inch/240_x_320_pixel/50_pin/unknown/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4025OO`** or the three words **actress skill hawk**.






## Drawing and model handoff

- **assembly** — Check touch calibration, interface straps, connector contact side and folded flex alignment before assembly. No board assignment.
- **board evidence** — Rank 649. All three match six anodes at 2&#x2013;5 and 48&#x2013;49, cathode 1, touch quartet and supply map. PiTFT+ has IM3..0=1110, 36 DC and 37 SCLK. Breakout and PyPortal route DB7..0 on 25&#x2013;32. Breakout labels XR as X- and XL as X+. Exact installed revisions unconfirmed.
- **dimensions** — 53.64 x 77.50 x 3.50 mm panel, 28.14 mm exposed flex. LCD active starts 3.35 mm from top, 2.52 mm in from sides.
- **land pattern** — Symbol only. Board pads are for the separate 0.5 mm socket with two shell lands. Do not assign the socket footprint to this panel.
- **marking** — No fixed legend on the screen in drawing or Adafruit 1743 photo. Omit annotations, protective film tab and any unverified rear or flex print.
- **model reference** — Unfolded nominal panel. Touch stack, backing, flex necks and colours approximate. No adhesive or folded installation model.
- **orientation** — Face up, unfolded tail down, exposed fingers facing viewer. Pin 1 right, pin 50 left. Resistive XR/YD/XL/YU at 44&#x2013;47. Alternate CTP labels do not establish a fitted controller.
- **package reference** — QC032TM50TP Rev C, p.1 front view and interface table. Integral flex, no socket.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Unknown |
| OOMP ID | `electronic_display_tft_3_2_inch_240_x_320_pixel_50_pin_unknown_qc032tm50tp` |
| Type | Display |
| Package / style | tft |
| Outline | 53.64 &#x00D7; 105.64 mm |
| Documented pins | 50 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Six parallel branches, common cathode. Diagram gives VF 3.0 to 3.4 V and IF 90 mA for the backlight. |
| Display | ILI9341 240 x RGB x 320, transmissive positive, 6 o&#x2019;clock |
| Operating temperature | -20 to +70 C |





## Engineering drawings


[![QC032TM50TP 3.2 inch 240 x 320 resistive touch TFT with 50-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 64.8 mm |
| Active Width | 48.6 mm |
| Finger Length | 3.5 mm |
| Finger Width | 0.35 mm |
| Flex Width | 25.5 mm |
| Height | 3.5 mm |
| Length | 53.64 mm |
| Panel Length | 77.5 mm |
| Pitch | 0.5 mm |
| Tail Thickness | 0.3 mm |
| Width | 105.64 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `QC032TM50TP` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LEDK | passive |
| 2 | LEDA1 | passive |
| 3 | LEDA2 | passive |
| 4 | LEDA3 | passive |
| 5 | LEDA4 | passive |
| 6 | IM0 | input |
| 7 | IM1 | input |
| 8 | IM2 | input |
| 9 | IM3 | input |
| 10 | ~{RESET} | input |
| 11 | VSYNC | input |
| 12 | HSYNC | input |
| 13 | DOTCLK | input |
| 14 | DE | input |
| 15 | DB17 | bidirectional |
| 16 | DB16 | bidirectional |
| 17 | DB15 | bidirectional |
| 18 | DB14 | bidirectional |
| 19 | DB13 | bidirectional |
| 20 | DB12 | bidirectional |
| 21 | DB11 | bidirectional |
| 22 | DB10 | bidirectional |
| 23 | DB9 | bidirectional |
| 24 | DB8 | bidirectional |
| 25 | DB7 | bidirectional |
| 26 | DB6 | bidirectional |
| 27 | DB5 | bidirectional |
| 28 | DB4 | bidirectional |
| 29 | DB3 | bidirectional |
| 30 | DB2 | bidirectional |
| 31 | DB1 | bidirectional |
| 32 | DB0 | bidirectional |
| 33 | SDO | output |
| 34 | SDI | input |
| 35 | ~{RD} | input |
| 36 | ~{WR}/RS | input |
| 37 | RS/SCL | input |
| 38 | ~{CS} | input |
| 39 | TE | output |
| 40 | IOVCC | power_in |
| 41 | IOVCC | power_in |
| 42 | VCI | power_in |
| 43 | GND | power_in |
| 44 | XR | passive |
| 45 | YD | passive |
| 46 | XL | passive |
| 47 | YU | passive |
| 48 | LEDA5 | passive |
| 49 | LEDA6 | passive |
| 50 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-2-8-and-3-2-color-tft-touchscreen-breakout-v2/downloads)



Adafruit 3.2 inch raw display drawing QC032TM50TP Rev C, 2015-04-02. Model on drawing, OEM and orderability unverified. Product 1743 photo shows an assembled breakout.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_3_2_inch_240_x_320_pixel_50_pin_unknown_qc032tm50tp)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `3_2_inch` |
| 5 | `240_x_320_pixel` |
| 6 | `50_pin` |
| 14 | `unknown` |
| 15 | `qc032tm50tp` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_3_2_inch_240_x_320_pixel_50_pin_unknown_qc032tm50tp.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_3_2_inch_240_x_320_pixel_50_pin_unknown_qc032tm50tp)



[Browse this category](../../navigation/electronic/display/tft/3_2_inch/240_x_320_pixel/50_pin/unknown/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).