# Adafruit 398 positive 16 x 2 character LCD with RGB backlight

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/lcd/16_x_2_character/rgb_backlight/18_pin/adafruit/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`545CUH`** or the three words **loan similar picnic**.






## Drawing and model handoff

- **assembly** — Verify actual row, header and spacer height, rear insulation, contrast and RGB current before assignment. Use module hole diameter for hardware sizing. No automatic board replacement.
- **board evidence** — Pi plate and both RGB shield revisions match VSS, +5 V at 2/15, VO pot, RS/RW/E on GPB7..5, DB4..7 on GPB4..1, DB0..3 open and RGB on 16..18. Photo supports positive option. Board files do not specify positive versus negative.
- **dimensions** — 80 &#x00D7; 36 mm PCB, 1.6 thick, 8.6 mm front projection. 13 mm maximum overall. Four module holes &#x00D8;2.5 on 75 &#x00D7; 31.
- **land pattern** — OOMP_Custom:electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398 follows LCD1602-RGB. Host &#x00D8;1.0 PTH on 2.54 pitch from (-32,-15.5), four &#x00D8;2.8 NPTH centred (&#x00B1;37.5,&#x00B1;15.5). Check copper clearance beneath bezel tabs.
- **marking** — Unpowered LCD has no fixed display text. Front PCB endpoints 1 and 18, rear revision and component labels omitted from this plain illustration.
- **model reference** — Diagram and 398-11/12 photos. Rear resin caps use remaining height allowance. Bezel, finish, rings and pad shapes approximate. No supplied accessories modelled.
- **orientation** — View from front. Pin 1 upper left, 18 upper right of header. Use only the upper row. Diagram text for 16 holes and 17 pitches is inconsistent. Both photos confirm two rows of 18, 1 at left.
- **package reference** — Adafruit 398. Positive character LCD module with two alternate 18-way rows. Separate header and trimmer excluded.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Adafruit |
| OOMP ID | `electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398` |
| Type | Display |
| Package / style | lcd |
| Outline | 80.0 &#x00D7; 36.0 mm |
| Documented pins | 18 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Common anode, red green blue cathodes with individual onboard 200 &#x03A9; resistors per listing |
| Forward voltage | Typical listing values R 2.2 V, G and B 3.4 V |
| Interface | HD44780-compatible parallel, 16 columns by 2 lines |
| Logic | 5 V application |





## Engineering drawings


[![Adafruit 398 positive 16 x 2 character LCD with RGB backlight A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Bezel Length | 71.3 mm |
| Bezel Width | 26.3 mm |
| Height | 13.0 mm |
| Length | 80.0 mm |
| Module Hole Diameter | 2.5 mm |
| Mount Hole Pitch X | 75.0 mm |
| Mount Hole Pitch Y | 31.0 mm |
| Pcb Thickness | 1.6 mm |
| Pitch | 2.54 mm |
| Width | 36.0 mm |
| Window Length | 64.5 mm |
| Window Width | 16.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `398` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VSS | power_in |
| 2 | VDD | power_in |
| 3 | VO | input |
| 4 | RS | input |
| 5 | RW | input |
| 6 | E | input |
| 7 | DB0 | bidirectional |
| 8 | DB1 | bidirectional |
| 9 | DB2 | bidirectional |
| 10 | DB3 | bidirectional |
| 11 | DB4 | bidirectional |
| 12 | DB5 | bidirectional |
| 13 | DB6 | bidirectional |
| 14 | DB7 | bidirectional |
| 15 | LED+ | passive |
| 16 | -RED | passive |
| 17 | -GREEN | passive |
| 18 | -BLUE | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `lcd` |
| 4 | `16_x_2_character` |
| 5 | `rgb_backlight` |
| 6 | `18_pin` |
| 14 | `adafruit` |
| 15 | `398` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_lcd_16_x_2_character_rgb_backlight_18_pin_adafruit_398)



[Browse this category](../../navigation/electronic/display/lcd/16_x_2_character/rgb_backlight/18_pin/adafruit/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).