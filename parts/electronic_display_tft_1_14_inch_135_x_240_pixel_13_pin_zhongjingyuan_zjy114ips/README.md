# Zhongjingyuan ZJY114IPS 1.14 inch 135 &#x00D7; 240 RGB SPI TFT LCD with 13-way wrap-under flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/1_14_inch/135_x_240_pixel/13_pin/zhongjingyuan/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`87VCUJ`** or the three words **sport become month**.






## Drawing and model handoff

- **assembly** — Hold for physical fold and registration check and manufacturer confirmation of cover code. Check LED driver and 3.3 V tolerance. No stencil on tail.
- **board evidence** — Rank 331. Five rear placements MR90 or MR270. 1,2,9 open. SPI on 3&#x2013;7, 8/13 ground, 10 supply, 11 LEDK and 12 LEDA confirmed. All suppress paste. Backlight and logic supplies may differ.
- **dimensions** — Panel 17.60 &#x00D7; 31.00 &#x00D7; 1.60 mm. Flat flex extends 15.85 mm, width 12.40 at end, 0.13 thick. Two &#x00D8;1 holes 10.40 apart.
- **land pattern** — Adafruit Eagle pattern, no paste. Thirteen 0.35 &#x00D7; 1.70 mm lands, pitch 0.70. NPTH centres 3.70 from row vs 3.15 nominal on 1.70 finger side. Check 0.55 setback difference and 0.02 lateral offset.
- **marking** — Mechanical drawing p. 5. Display off, leave blank. Omit diagram annotations, removable film, unconfirmed flex lot and factory codes.
- **model reference** — Unfolded display with front and rear contacts per p. 5. Neck, layer stack and frame illustrative. Folded clearance requires separate verification.
- **orientation** — Viewing face up, tail below, pin 1 on right. Rear view pin 1 on left. KiCad master normalized to front. Flip for source rear assemblies.
- **package reference** — 135 columns by 240 rows, sold as 240 &#x00D7; 135 landscape. TFT with integral flex, no separate socket.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Zhongjingyuan Technology |
| OOMP ID | `electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips` |
| Type | Display |
| Package / style | tft |
| Outline | 17.6 &#x00D7; 46.85 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | One white LED, 2.9 to 3.1 V, 20 mA listed. Use current limiting. |
| Driver | ST7789V, 4-wire SPI |
| Supply voltage | VDD 2.4&#x2013;3.3 V, interface 1.65&#x2013;3.3 V |
| Temperature | -20 to +70 &#x00B0;C |





## Engineering drawings


[![Zhongjingyuan ZJY114IPS 1.14 inch 135 &#x00D7; 240 RGB SPI TFT LCD with 13-way wrap-under flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 24.912 mm |
| Active Width | 14.864 mm |
| Height | 1.6 mm |
| Lead Pitch | 0.7 mm |
| Length | 17.6 mm |
| Panel Height | 31 mm |
| Panel Width | 17.6 mm |
| Width | 46.85 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZJY114IPS` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | NC | no_connect |
| 3 | SDA | bidirectional |
| 4 | SCL | input |
| 5 | RS | input |
| 6 | ~{RESET} | input |
| 7 | ~{CS} | input |
| 8 | GND | power_in |
| 9 | NC | no_connect |
| 10 | VDD | power_in |
| 11 | LEDK | passive |
| 12 | LEDA | passive |
| 13 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-1-14-240x135-color-tft-breakout/downloads)



Zhongjingyuan ZJY114IPS Rev A via Adafruit 1.14 inch TFT downloads. Cover and drawing p. 5 govern identification. Page 4 mentions LH114T-IG01, not confirmed as an alias. Pins p. 6, electrical p. 7.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `1_14_inch` |
| 5 | `135_x_240_pixel` |
| 6 | `13_pin` |
| 14 | `zhongjingyuan` |
| 15 | `zjy114ips` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips)



[Browse this category](../../navigation/electronic/display/tft/1_14_inch/135_x_240_pixel/13_pin/zhongjingyuan/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).