# Univision UG-2864KSWLG01 1.3 inch 128 &#x00D7; 64 white SSD1306 OLED with 30-way solder tail

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/1_3_inch/128_x_64_pixel/white/30_pin/univision_semicon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`68S54H`** or the three words **parade critic bridge**.






## Drawing and model handoff

- **assembly** — Hold board substitution. Preliminary p. 7 floats pins 2&#x2013;5 and requires external VCC. U5 uses charge pump. Confirm stocked panel revision, drive firmware, supply and fold clearance before fitting.
- **board evidence** — Portability Shield U5 LCD-19994 names this PDF and STEP. BS0/1/2=010, D0 SCL, D1+D2 SDA, 390k IREF. C11 and C14 each 1 &#x00B5;F on pump pairs. VCC has C15 only.
- **dimensions** — Glass 34.50 &#x00D7; 23 &#x00D7; 1.45. 35 flat including tail. Active 29.42 &#x00D7; 14.70 inset 2.54 from left and 2.1 from top. Fingers 0.40 &#x00D7; 2 on 0.70 pitch.
- **land pattern** — U5 folded layout on F.Cu. Pad 1 at (&#x2212;10.15,1), 30 at (10.15,1). 0.35 &#x00D7; 0.75 lands. &#x00D8;0.80 tooling at (&#x00B1;8,5.75). Reserve entire glass outline. Verify wetting and fold jig. Drawing 4.75 from finger end, board 4.75 from pad centre.
- **marking** — C113322 viewing face blank under removable film. Rear label has variable trace codes. Omit sticker and pull tab.
- **model reference** — Show flat unpowered panel and flex as supplied. Simplify glue, tracks and glass layers. Folded placement differs from display bounds.
- **orientation** — Viewing face up and flat tail down, 1 left to 30 right. Fold behind glass with contact side facing PCB. Pin 6 labelled VBAT on drawing and VDDB in table.
- **package reference** — Univision UG-2864KSWLG01, UT-0206-P05 tail. PDF p. 6 plan and folded side view. Bare panel, no breakout or connector.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Univision Semicon |
| OOMP ID | `electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01` |
| Type | Display |
| Package / style | oled |
| Outline | 34.5 &#x00D7; 35.0 mm |
| Documented pins | 30 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Controller | SSD1306 |
| Display | 128 &#x00D7; 64 white PMOLED, 1/64 duty |
| External panel supply v | 11.5&#x2013;12.5 per preliminary specification |
| Interface | I2C, SPI 3 or 4 wire, 8-bit 6800 or 8080 |
| Logic ground | Ground 1, 8, 29 and 30. Leave 7 open. |
| Logic supply v | 1.65&#x2013;3.3 |





## Engineering drawings


[![Univision UG-2864KSWLG01 1.3 inch 128 &#x00D7; 64 white SSD1306 OLED with 30-way solder tail A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 14.7 mm |
| Active Width | 29.42 mm |
| Contacts | 30 mm |
| Height | 1.45 mm |
| Length | 34.5 mm |
| Panel Depth | 23.0 mm |
| Pitch | 0.7 mm |
| Pixel Pitch | 0.23 mm |
| Tail Extension | 12.0 mm |
| Tail Width | 22.0 mm |
| Width | 35.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `UG-2864KSWLG01` |
| JLCPCB | [`C113322`](https://jlcpcb.com/partdetail/C113322) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC(GND) | passive |
| 2 | C2P | passive |
| 3 | C2N | passive |
| 4 | C1P | passive |
| 5 | C1N | passive |
| 6 | VDDB/VBAT | power_in |
| 7 | NC | no_connect |
| 8 | VSS | power_in |
| 9 | VDD | power_in |
| 10 | BS0 | input |
| 11 | BS1 | input |
| 12 | BS2 | input |
| 13 | ~{CS} | input |
| 14 | ~{RES} | input |
| 15 | D/~{C} | input |
| 16 | R/~{W} | input |
| 17 | E/~{RD} | input |
| 18 | D0 | bidirectional |
| 19 | D1 | bidirectional |
| 20 | D2 | bidirectional |
| 21 | D3 | bidirectional |
| 22 | D4 | bidirectional |
| 23 | D5 | bidirectional |
| 24 | D6 | bidirectional |
| 25 | D7 | bidirectional |
| 26 | IREF | passive |
| 27 | VCOMH | passive |
| 28 | VCC | power_in |
| 29 | VLSS | power_in |
| 30 | NC(GND) | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



LCSC C113322 identifies UG (Univision Semicon). Futureway preliminary SAS1-09091-A, PDF pp. 5&#x2013;8, 11. Drawing DMX2864SDGF91 A. Portability Shield U5 supplies folded land geometry. Verify power circuit against production revision before assignment.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `1_3_inch` |
| 5 | `128_x_64_pixel` |
| 6 | `white` |
| 7 | `30_pin` |
| 14 | `univision_semicon` |
| 15 | `ug_2864kswlg01` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_1_3_inch_128_x_64_pixel_white_30_pin_univision_semicon_ug_2864kswlg01)



[Browse this category](../../navigation/electronic/display/oled/1_3_inch/128_x_64_pixel/white/30_pin/univision_semicon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).