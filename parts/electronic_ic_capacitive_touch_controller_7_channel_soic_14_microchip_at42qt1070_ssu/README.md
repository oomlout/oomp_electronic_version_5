# Microchip Atmel AT42QT1070-SSU 7-channel QTouch capacitive touch controller, SOIC-14

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/capacitive_touch_controller/7_channel/soic_14/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`14SGHB`** or the three words **brown explain later**.






## Drawing and model handoff

- **assembly** — Set MODE before power-up. Check pull-ups, LED current, bypass and sensor routing. Use guard behaviour on KEY0.
- **board evidence** — Adafruit IC1 standalone. 1, 2 and 4 high, 14 ground. 3 guard output, 5&#x2013;8 outputs 4&#x2013;1 sink LEDs. 9&#x2013;13 via R5&#x2013;R1 to keys 4&#x2013;0. Guard is not a fifth independent key.
- **dimensions** — 14S1 mould 3.80&#x2013;4.00 &#x00D7; 8.55&#x2013;8.75, overall span 5.80&#x2013;6.20. Height 1.35&#x2013;1.75. Pitch 1.27 mm.
- **land pattern** — 0.60 &#x00D7; 1.95 at 4.95 row centres vs Adafruit 0.60 &#x00D7; 2.20 at 5.20. Same pitch, rotated. No EP.
- **marking** — P. 26 allows two legends. Adafruit 1362-10 shows ATMEL above QT1070 1R5. Retain this observed revision. Omit origin, trace and date fields.
- **model reference** — KiCad SOIC-14, maximum height. Dot, lead bends and print positions illustrative.
- **orientation** — Top with pin 1 at lower left of readable mark. Rotate to match KiCad index.
- **package reference** — SSU SOIC 14S1 150 mil. Exclude 20-pin VQFN.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_capacitive_touch_controller_7_channel_soic_14_microchip_at42qt1070_ssu` |
| Type | IC |
| Package / style | soic 14 |
| Outline | 6.0 &#x00D7; 8.7 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channels | Up to seven I2C keys or four standalone keys plus fixed guard |
| Load | 1 to 30 pF per key |
| Supply | 1.8 to 5.5 V |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Microchip Atmel AT42QT1070-SSU 7-channel QTouch capacitive touch controller, SOIC-14 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 3.9 mm |
| Height | 1.75 mm |
| Lead Pitch | 1.27 mm |
| Length | 6.0 mm |
| Width | 8.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AT42QT1070-SSU` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | MODE | input |
| 3 | SDA/OUT0 | open_collector |
| 4 | ~{RESET} | input |
| 5 | ~{CHANGE}/OUT4 | open_collector |
| 6 | SCL/OUT3 | open_collector |
| 7 | OUT2/KEY6 | bidirectional |
| 8 | OUT1/KEY5 | bidirectional |
| 9 | KEY4 | bidirectional |
| 10 | KEY3 | bidirectional |
| 11 | KEY2 | bidirectional |
| 12 | KEY1 | bidirectional |
| 13 | KEY0 | bidirectional |
| 14 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/AT42QT1070)



Atmel 9596C pp. 2, 4, 6, 22, 24, 26 and 28. Adafruit 1362 https://cdn-shop.adafruit.com/970x728/1362-10.jpg saved as queue/301_600/evidence/505/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_capacitive_touch_controller_7_channel_soic_14_microchip_at42qt1070_ssu)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `capacitive_touch_controller` |
| 4 | `7_channel` |
| 5 | `soic_14` |
| 14 | `microchip` |
| 15 | `at42qt1070_ssu` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_capacitive_touch_controller_7_channel_soic_14_microchip_at42qt1070_ssu.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_capacitive_touch_controller_7_channel_soic_14_microchip_at42qt1070_ssu.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Soic-14 3.9x8.7mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-14_3.9x8.7mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_capacitive_touch_controller_7_channel_soic_14_microchip_at42qt1070_ssu)



[Browse this category](../../navigation/electronic/ic/capacitive_touch_controller/7_channel/soic_14/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).