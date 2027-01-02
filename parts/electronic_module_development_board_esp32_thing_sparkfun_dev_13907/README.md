# SparkFun DEV-13907 ESP32 Thing WiFi and Bluetooth development board

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/development_board/esp32/thing/sparkfun/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9741KW`** or the three words **two six average**.






## Drawing and model handoff

- **assembly** — HOLD assembly. Verify populated Y2 on GPIO32/33 against CTRL5/4, GPIO5 LED and boot straps, 3.3 V feedback limits. Avoid backfeeding host USB via jumper and 5 V. Check socket height, header fit, antenna clearance and revision.
- **board evidence** — Rank 933. SparkFun ESP32 Power Control Shield B1 explicitly DEV-13907. All 40 agree with J1/J2. VUSB 39 on 5V, 36 on 3.3V. FB2/4/6 use GPIO34/39/36. GPIO25/18/23/33/32/19 control outputs. GPIO5 common D1.
- **dimensions** — PCB 25.40 &#x00D7; 58.928 mm, corners 0.635. PCB thickness 1.6, USB lip projection 1 and assembled 6.6 mm height estimated. Add header stack.
- **land pattern** — B1 drill &#x00D8;1.016, annuli &#x00D8;1.8796, 2.54 pitch on 22.86 centres. Allow space for cables. Antenna keepout across every layer beyond last header pair requires manual review.
- **marking** — White ESP32 Thing upright by antenna per front photo and EAGLE layer 21. Omit logo artwork, small component legends and variable codes.
- **model reference** — Board placement from SparkFun EAGLE. Connector shells, buttons, IC details and passive population simplified.
- **orientation** — Top view, USB below and antenna above. Shield B1 pads 1&#x2013;20 are J1.1&#x2013;20 from lower left, 21&#x2013;40 are J2.20&#x2013;1 from upper right.
- **package reference** — Original red Thing with micro USB, two 20-way rows, trace antenna and JST. Excludes Thing Plus and loose headers.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SparkFun |
| OOMP ID | `electronic_module_development_board_esp32_thing_sparkfun_dev_13907` |
| Type | Module |
| Package / style | development board |
| Outline | 25.4 &#x00D7; 59.928 mm |
| Documented pins | 40 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Controller | ESP32 up to 240 MHz, 4 MB SPI flash, FT231X USB serial. |
| Gpio | GPIO34&#x2013;39 input only. GPIO0 button, GPIO5 LED. Check crystal on GPIO32/33. |
| Power | 5 V USB raw input or single-cell LiPo, integral charger. 3.3 V logic. |





## Engineering drawings


[![SparkFun DEV-13907 ESP32 Thing WiFi and Bluetooth development board A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Drill | 1.016 mm |
| Header Pitch | 2.54 mm |
| Height | 6.6 mm |
| Lead Span | 48.26 mm |
| Length | 25.4 mm |
| Pcb Length | 58.928 mm |
| Row Spacing | 22.86 mm |
| Width | 59.928 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DEV-13907` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | VUSB | passive |
| 3 | VBAT | passive |
| 4 | GND | power_in |
| 5 | 3V3 | passive |
| 6 | CHIP_PU | input |
| 7 | GPIO13 | bidirectional |
| 8 | GPIO12 | bidirectional |
| 9 | GPIO14 | bidirectional |
| 10 | GPIO27 | bidirectional |
| 11 | GPIO26 | bidirectional |
| 12 | GPIO25 | bidirectional |
| 13 | GPIO35 | input |
| 14 | GPIO34 | input |
| 15 | GPIO33/XN | bidirectional |
| 16 | GPIO32/XP | bidirectional |
| 17 | GPIO39 | input |
| 18 | GPIO38 | input |
| 19 | GPIO37 | input |
| 20 | GPIO36 | input |
| 21 | GND | power_in |
| 22 | GPIO21 | bidirectional |
| 23 | TX0 | bidirectional |
| 24 | RX0 | bidirectional |
| 25 | GPIO22 | bidirectional |
| 26 | GPIO19 | bidirectional |
| 27 | GPIO23 | bidirectional |
| 28 | GPIO18 | bidirectional |
| 29 | GPIO5 | bidirectional |
| 30 | GPIO15 | bidirectional |
| 31 | GPIO2 | bidirectional |
| 32 | GPIO0 | bidirectional |
| 33 | GPIO4 | bidirectional |
| 34 | GPIO17 | bidirectional |
| 35 | GPIO16 | bidirectional |
| 36 | 3V3 | passive |
| 37 | GND | power_in |
| 38 | VBAT | passive |
| 39 | VUSB | passive |
| 40 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-esp32-thing.html)



SparkFun ESP32ThingV1a graphical sheet in queue/601_1100/evidence/933/graphical.pdf and esp32-thing v10 p. 1 schematic J1 and J2. Original ESP32 Thing EAGLE working.brd in the SparkFun ESP32 Thing project gives outline, PCB legends and positions. Manufacturer listing confirms 4 MB flash and FT231X.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_development_board_esp32_thing_sparkfun_dev_13907)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `development_board` |
| 4 | `esp32` |
| 5 | `thing` |
| 14 | `sparkfun` |
| 15 | `dev_13907` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_development_board_esp32_thing_sparkfun_dev_13907.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_development_board_esp32_thing_sparkfun_dev_13907.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_development_board_esp32_thing_sparkfun_dev_13907)



[Browse this category](../../navigation/electronic/module/development_board/esp32/thing/sparkfun/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).