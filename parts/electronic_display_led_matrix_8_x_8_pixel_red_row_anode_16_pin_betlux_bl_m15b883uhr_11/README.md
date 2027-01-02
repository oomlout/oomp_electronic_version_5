# BetLux BL-M15B883UHR-11 high brightness red 8 &#x00D7; 8 row-anode LED matrix

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/led_matrix/8_x_8_pixel/red/row_anode/16_pin/betlux/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4PYJSW`** or the three words **addict today various**.






## Drawing and model handoff

- **assembly** — Inspect fitted colour, polarity and firmware before use. Verify current limiting and multiplex duty, MCU limits and clearance underneath. Do not substitute a common-cathode row display.
- **board evidence** — TIMESQUARE LED1 names invert polarity. Watch.cpp OFF masks B=CA C=33 D=CC give rows 9/14/8/12/1/7/2/5 low on D5/B0/C2/B2/B4/C3/B5/D4. Columns 13/3/4/10/6/11/15/16 idle high through R1/R5/R2/R4/R3/R7/R6/R8 on D6/B6/C1/B1/C0/B7/B3/D7. Thus fitted B row anodes agree with firmware. Reject schematic alias.
- **dimensions** — 37.6 square, 10.3 to feet plus 4.5 &#x00B1;0.5 below. 4.7 pixel pitch. 5.4 housing depth. Feet and seams approximate.
- **land pattern** — p. 3 pitch 2.54 and span 28.2. &#x00D8;0.51 leads. Host &#x00D8;0.80 finished holes, 1.6764 copper. Exclude 881 with 28.4 span.
- **marking** — Side only. Adafruit matrixdot.jpg 2803 shows BL-M15B883UHR-11. Solid lettering on the near wall. Omit variable T1221. No top overlay.
- **model reference** — p. 3 and photo. Dark mask over 64 unlit milky diffusers, moulded feet and round pins. Ink, foot profile and lens finish illustrative.
- **orientation** — Face up with side lettering towards viewer. 1 at lower left, 8 lower right, 9 upper right. Install on reverse side with text facing the orientation dot.
- **package reference** — Red TIMESQUARE kit 1106 as photographed. UHR ultra red, black face with white diffusers. Other colours excluded.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | BetLux |
| OOMP ID | `electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11` |
| Type | Display |
| Package / style | led matrix |
| Outline | 37.60 &#x00D7; 37.60 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Forward current | 30 mA absolute maximum at 25 &#x00B0;C |
| Forward voltage | 2.10 V typical, 2.50 V max at 20 mA |
| Polarity | Rows anode, columns cathode |
| Power | 75 mW maximum per LED |
| Temperature | &#x2212;40 to +80 &#x00B0;C |
| Wavelength | 645 nm peak |





## Engineering drawings


[![BetLux BL-M15B883UHR-11 high brightness red 8 &#x00D7; 8 row-anode LED matrix A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 10.3 mm |
| Dot Diameter | 3.7 mm |
| Drill | 0.8 mm |
| Height | 14.8 mm |
| Lead Diameter | 0.51 mm |
| Lead Length Below Seat | 4.5 mm |
| Lead Pitch | 2.54 mm |
| Length | 37.6 mm |
| Pixel Pitch | 4.7 mm |
| Row Pitch | 28.2 mm |
| Width | 37.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BL-M15B883UHR-11` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | A5 | passive |
| 2 | A7 | passive |
| 3 | K2 | passive |
| 4 | K3 | passive |
| 5 | A8 | passive |
| 6 | K5 | passive |
| 7 | A6 | passive |
| 8 | A3 | passive |
| 9 | A1 | passive |
| 10 | K4 | passive |
| 11 | K6 | passive |
| 12 | A4 | passive |
| 13 | K1 | passive |
| 14 | A2 | passive |
| 15 | K7 | passive |
| 16 | K8 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/timesquare-watch-kit/kit-assembly)



BetLux BL-M15X883 pp. 1&#x2013;3. Adafruit TIMESQUARE guide photo 2803 and Watch.cpp port definitions archived in queue/301_600/evidence/542/. BL-M15X881 comparison drawing excluded.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `led_matrix` |
| 4 | `8_x_8_pixel` |
| 5 | `red` |
| 6 | `row_anode` |
| 7 | `16_pin` |
| 14 | `betlux` |
| 15 | `bl_m15b883uhr_11` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11)



[Browse this category](../../navigation/electronic/display/led_matrix/8_x_8_pixel/red/row_anode/16_pin/betlux/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).