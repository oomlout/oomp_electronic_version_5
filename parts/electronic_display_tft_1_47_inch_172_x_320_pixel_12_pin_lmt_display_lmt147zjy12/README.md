# LMT Display LMT147ZJY12 1.47 inch 172 &#x00D7; 320 round-corner IPS TFT, SPI, 12 solder fingers

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_47_inch/172_x_320_pixel/12_pin/lmt_display/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`9DNXDA`** or the three words **vacant brand drip**.






## Drawing and model handoff

- **assembly** — Confirm supply and LED limits, flex fold, soldering side, holes and land dimensions with supplier before fitting. Board identity unconfirmed.
- **board evidence** — Adafruit 5393 SPI display. All signals 1&#x2013;12 agree with table, 3 and 4 tied +3V3. Outline 19.4 &#x00D7; 36.3 matches within rounding. Check supply, LED drive and controller revision.
- **dimensions** — Supplier panel 19.39 &#x00D7; 36.28 &#x00D7; 1.46 mm, 0.7 mm solder pitch. Flex extension estimated from front photo. Active area 17.4 &#x00D7; 32.35 mm estimated from source assembly.
- **land pattern** — Symbol only. No land drawing. Board has 12 solder pads 0.4 &#x00D7; 2 at 0.7 mm pitch plus two holes. Verify wrap and indexing.
- **marking** — No verified complete fixed flex legend. Omit flex text and show unpowered front.
- **model reference** — Supplier front photo, left option. Flex shape, holes, contact lengths, corner radii and layer thicknesses estimated for display.
- **orientation** — Face up, unfolded tail down. 12 at left per left photo. Check contact side when folded.
- **package reference** — 12-pin solder version. Exclude LMT147ZJY08 and Golden Morning T147B7-C08-12, both eight-pin connector tails.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | LMT Display |
| OOMP ID | `electronic_display_tft_1_47_inch_172_x_320_pixel_12_pin_lmt_display_lmt147zjy12` |
| Type | Display |
| Package / style | tft |
| Outline | 19.39 &#x00D7; 49.48 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Brightness | 350 cd/m&#x00B2; typical |
| Driver | ST7789V3, 4-wire SPI |
| Operating temperature | -20 to +70 C |
| Ratings | VDD, logic and backlight limits unspecified on listing. |





## Engineering drawings


[![LMT Display LMT147ZJY12 1.47 inch 172 &#x00D7; 320 round-corner IPS TFT, SPI, 12 solder fingers A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Flex Projection Estimate | 13.2 mm |
| Height | 1.46 mm |
| Lead Pitch | 0.7 mm |
| Length | 19.39 mm |
| Panel Height | 36.28 mm |
| Panel Width | 19.39 mm |
| Width | 49.48 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LMT147ZJY12` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | LED-K | passive |
| 3 | LED-A | passive |
| 4 | VDD | power_in |
| 5 | GND | power_in |
| 6 | GND | power_in |
| 7 | D/C | input |
| 8 | ~{CS} | input |
| 9 | SCL | input |
| 10 | SDA | input |
| 11 | ~{RESET} | input |
| 12 | GND | power_in |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_47_inch_172_x_320_pixel_12_pin_lmt_display_lmt147zjy12)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_47_inch` |
| 5 | `172_x_320_pixel` |
| 6 | `12_pin` |
| 14 | `lmt_display` |
| 15 | `lmt147zjy12` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_1_47_inch_172_x_320_pixel_12_pin_lmt_display_lmt147zjy12.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_47_inch_172_x_320_pixel_12_pin_lmt_display_lmt147zjy12)



[Browse this category](../../navigation/electronic/display/tft/1_47_inch/172_x_320_pixel/12_pin/lmt_display/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).