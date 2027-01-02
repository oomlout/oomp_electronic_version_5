# WiseChip UG-2828TSWIG01 1.12 inch 128 &#x00D7; 128 white OLED with SH1107 and 22 solder fingers

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_12_inch/128_x_128_pixel/white/22_pin/wisechip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7PPK4X`** or the three words **shield pioneer dance**.






## Drawing and model handoff

- **assembly** — Check VPP, reserved pads, D2 in I2C, bend zone and IREF. Power logic first, enable VPP after initialization and wait 100 ms. Follow section 4.2 for shutdown.
- **board evidence** — Adafruit X2 outline 26 &#x00D7; 30, active 20 square. VPP net 12V below spec. 4 and 22 grounded vs NC. 2 bypass, 3 logic, 5 mode, 6 low, 7 IREF, 8&#x2013;14 controls and data, 15&#x2013;20 low, 21 ground. No automatic match.
- **dimensions** — 25.90 &#x00D7; 30.10 &#x00D7; 1.20 nominal, 41.20 overall with 11.1 projection. Tail tip 19.3 wide, fingers 0.40 &#x00D7; 1.80 on 0.70 pitch. 1.0 mm holes at &#x00B1;8.65.
- **land pattern** — Board-derived wrap-under. Solder on rear of board. 22 no-paste lands 0.40 &#x00D7; 2.50 at 0.70 mm. Row 10 mm below centre. Tooling holes 1.0 at &#x00B1;8.65, y 13.5. Check fold allowance, contact face and 3.5 hole-to-row centres vs 3.1 nominal finger centre.
- **marking** — No fixed legend shown on assembled face. Omit protective tab, drawing annotations and production codes.
- **model reference** — PDF p. 6 glass and holes, simplified polarizer, driver, bonding layers, contact surface and tail radii.
- **orientation** — Unfolded front, tail down, 1 left. Land master viewed from solder side, 1 right. Flip onto back copper for display on front.
- **package reference** — UG-2828TSWIG01, white 128 &#x00D7; 128 COG. 22 terminal solder flex UT-0607-P01.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WiseChip Semiconductor |
| OOMP ID | `electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01` |
| Type | Display |
| Package / style | oled |
| Outline | 25.9 &#x00D7; 41.2 mm |
| Documented pins | 22 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Display | 13 to 14 V, nominal 13.5 V |
| Driver | SH1107, SPI, I2C, 8-bit 6800 or 8080 |
| Logic | 1.65 to 3.5 V |
| Operating temperature | -40 to +70 C |





## Engineering drawings


[![WiseChip UG-2828TSWIG01 1.12 inch 128 &#x00D7; 128 white OLED with SH1107 and 22 solder fingers A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Side | 20.076 mm |
| Flex Projection | 11.1 mm |
| Height | 1.2 mm |
| Hole Pitch | 17.3 mm |
| Lead Pitch | 0.7 mm |
| Length | 25.9 mm |
| Panel Height | 30.1 mm |
| Panel Width | 25.9 mm |
| Width | 41.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-2828TSWIG01` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VPP | power_in |
| 2 | VCOMH | output |
| 3 | VDD | power_in |
| 4 | NC | no_connect |
| 5 | IM1 | input |
| 6 | IM2 | input |
| 7 | IREF | output |
| 8 | ~{CS} | input |
| 9 | ~{RES} | input |
| 10 | A0 | input |
| 11 | ~{WR} | input |
| 12 | E/~{RD} | input |
| 13 | D0 | bidirectional |
| 14 | D1 | bidirectional |
| 15 | D2 | bidirectional |
| 16 | D3 | bidirectional |
| 17 | D4 | bidirectional |
| 18 | D5 | bidirectional |
| 19 | D6 | bidirectional |
| 20 | D7 | bidirectional |
| 21 | GND | power_in |
| 22 | NC | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.actron.de/wp-content/uploads/SAS1-0D042-B_UG-2828TSWIG01-WiseChip.pdf)



WiseChip SAS1-0D042-B PDF pp. 5&#x2013;10 and 19. UT-0607-P01 drawing. Adafruit guide names the driver only. LMT112ZJY22 listing lacks dimensions. Do not alias the ZJY-2828TSWAG01 cover or the differing filename.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_12_inch` |
| 5 | `128_x_128_pixel` |
| 6 | `white` |
| 7 | `22_pin` |
| 14 | `wisechip` |
| 15 | `ug_2828tswig01` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_12_inch_128_x_128_pixel_white_22_pin_wisechip_ug_2828tswig01)



[Browse this category](../../navigation/electronic/display/oled/1_12_inch/128_x_128_pixel/white/22_pin/wisechip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).