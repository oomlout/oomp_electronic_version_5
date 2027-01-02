# Adafruit 3101 soft tactile pushbutton, 8 mm, SPST normally open, through-hole

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/tactile/through_hole/8_mm/soft/adafruit/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`7MNQEM`** or the three words **seminar early mushroom**.






## Drawing and model handoff

- **assembly** — Verify seating and button travel with actual stock. Check the board&#x2019;s 0.25 mm per-side hole offset before use. Retain original board pending physical review.
- **board evidence** — Joy Button PCB package explicitly names Adafruit PID 3101. S1&#x2013;S4 top pairs 1/2 to A, B, X, Y respectively and bottom 3/4 GND. Map 1&#x2013;4 to A&#x2013;D. Original &#x00D8;1 holes on 8.5 &#x00D7; 4.5.
- **dimensions** — 7.8 square housing, 3 high. Plunger &#x00D8;3.5, overall seated height 5.5 per drawing versus 4.9 listed. Below-board 3.85 and outer kink span 9.4.
- **land pattern** — OOMP_Custom:electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101 uses the linked drawing&#x2019;s four &#x00D8;1 holes at 8 &#x00D7; 4.5. 1.8 lands. Terminal sections 0.7 &#x00D7; 0.3.
- **marking** — No visible text in product photo or drawing. Plain pale grey actuator with black retaining webs.
- **model reference** — Display shape follows drawing seated height. Four moulded retaining webs, simplified elastomer taper and kinked leads. Colour estimated from photo.
- **orientation** — Top view A B across upper row, C D across lower. Actuator normal to PCB. Press bridges the two rows.
- **package reference** — Adafruit C4817-001 soft silicone plunger, PA66 black housing, silver-plated brass terminals per drawing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Adafruit |
| OOMP ID | `electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101` |
| Type | Switch |
| Package / style | tactile |
| Outline | 9.4 &#x00D7; 7.8 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contacts | SPST-NO momentary. A and B common, C and D common. |
| Minimum cycles | 50000 |
| Operating force | 120 &#x00B1;40 gf per drawing only. Adafruit describes the force as undocumented. Verify actual lot. |
| Rating | 12 V DC 50 mA |





## Engineering drawings


[![Adafruit 3101 soft tactile pushbutton, 8 mm, SPST normally open, through-hole A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Actuator Diameter | 3.5 mm |
| Body Height | 3.0 mm |
| Body Length | 7.8 mm |
| Height | 9.35 mm |
| Lead Length | 3.85 mm |
| Lead Pitch | 4.5 mm |
| Length | 9.4 mm |
| Row Spacing | 8.0 mm |
| Seated Height | 5.5 mm |
| Width | 7.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `3101` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A | NO1 | passive |
| B | NO1 | passive |
| C | NO2 | passive |
| D | NO2 | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `tactile` |
| 4 | `through_hole` |
| 5 | `8_mm` |
| 6 | `soft` |
| 14 | `adafruit` |
| 15 | `3101` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101)



[Browse this category](../../navigation/electronic/switch/tactile/through_hole/8_mm/soft/adafruit/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).