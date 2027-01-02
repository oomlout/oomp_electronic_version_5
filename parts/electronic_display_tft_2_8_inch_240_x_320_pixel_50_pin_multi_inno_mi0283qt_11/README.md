# Multi-Inno MI0283QT-11 2.8 inch 240 &#x00D7; 320 TFT with resistive touch and 50-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/2_8_inch/240_x_320_pixel/50_pin/multi_inno/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2DJ5EW`** or the three words **diagram canoe powder**.






## Drawing and model handoff

- **assembly** — Check touch axis polarity, calibration, socket contact side and fold clearance. Verify fitted revision and resistive population, particularly on PiTFT. Capacitive DT280QV10-CT is separate.
- **board evidence** — Adafruit resistive Touch Shield TFT1 and PiTFT+ U$2. Both IM3..0=1110 serial II, DB bus common, 33 MISO, 34 MOSI, 36 DC, 37 SCLK, 38 CS, 40&#x2013;42 at 3.3 V, 43 and 48&#x2013;50 ground. XR YD XL YU on 44&#x2013;47. PiTFT shares those with capacitive signals.
- **dimensions** — 50.20 &#x00D7; 69.30 &#x00D7; 4.00 excluding tape. Active area offset 3.50 from sides and 3.20 from top. Flex extends 26.70 &#x00B1;0.50. Tip 25.50 wide &#x00D7; 0.30 thick.
- **land pattern** — Symbol only. 50 contacts on 0.50 pitch plus two mechanical lands on boards belong to a separate socket. Do not place panel on that copper.
- **marking** — No permanent front text in p.5 or Adafruit 1651 shield photograph. Omit drawing callouts, temporary film, unverified flex and rear print.
- **model reference** — Multi-Inno drawing. Estimated frame, layer split, FPC necks, component blocks and stiffener. No tape or folded geometry.
- **orientation** — View front, tail down. Contacts facing viewer, pin 1 on right, pin 50 left. Touch X+ Y+ X&#x2212; Y&#x2212; on 44&#x2013;47. LEDK 1 and LEDA1&#x2013;4 on 2&#x2013;5.
- **package reference** — MI0283QT-11 rev 1.2 p.5, unfolded panel with integral FPC.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Multi-Inno Technology |
| OOMP ID | `electronic_display_tft_2_8_inch_240_x_320_pixel_50_pin_multi_inno_mi0283qt_11` |
| Type | Display |
| Package / style | tft |
| Outline | 50.2 &#x00D7; 96.0 mm |
| Documented pins | 50 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Four parallel LEDs, common cathode. 3.2 V typical, 3.4 V maximum at 80 mA total |
| Display | ILI9341 240 &#x00D7; RGB &#x00D7; 320, 2.83 inch TFT, transmissive positive, 6 o&#x2019;clock |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Supply v | VCI 2.5&#x2013;3.3, VDDI 1.65&#x2013;3.3, nominal 2.8 |





## Engineering drawings


[![Multi-Inno MI0283QT-11 2.8 inch 240 &#x00D7; 320 TFT with resistive touch and 50-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Length | 57.6 mm |
| Active Width | 43.2 mm |
| Finger Length | 3.5 mm |
| Finger Width | 0.35 mm |
| Flex Width | 25.5 mm |
| Height | 4.0 mm |
| Length | 50.2 mm |
| Panel Length | 69.3 mm |
| Pitch | 0.5 mm |
| Tail Thickness | 0.3 mm |
| Width | 96.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MI0283QT-11` |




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
| 36 | ~{WRX}/D_CX | input |
| 37 | D_CX/SCL | input |
| 38 | ~{CSX} | input |
| 39 | TE | output |
| 40 | VDDI | power_in |
| 41 | VDDI | power_in |
| 42 | VCI | power_in |
| 43 | GND | power_in |
| 44 | X+ | passive |
| 45 | Y+ | passive |
| 46 | X- | passive |
| 47 | Y- | passive |
| 48 | GND | power_in |
| 49 | GND | power_in |
| 50 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-2-8-tft-touch-shield-v2/downloads)



Adafruit 2.8 inch shield v2 downloads, Raw Resistive TFT. MI0283QT-11 internal revision 1.2 dated 2012-11-26 despite V1.1 filename. Outline p.5, ratings pp.4,6, interface pp.10&#x2013;11. Product 1651 shows the assembled shield.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_2_8_inch_240_x_320_pixel_50_pin_multi_inno_mi0283qt_11)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `2_8_inch` |
| 5 | `240_x_320_pixel` |
| 6 | `50_pin` |
| 14 | `multi_inno` |
| 15 | `mi0283qt_11` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_2_8_inch_240_x_320_pixel_50_pin_multi_inno_mi0283qt_11.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_2_8_inch_240_x_320_pixel_50_pin_multi_inno_mi0283qt_11)



[Browse this category](../../navigation/electronic/display/tft/2_8_inch/240_x_320_pixel/50_pin/multi_inno/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).