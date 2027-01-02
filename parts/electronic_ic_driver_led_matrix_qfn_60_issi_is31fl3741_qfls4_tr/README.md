# ISSI IS31FL3741-QFLS4-TR 39 &#x00D7; 9 matrix LED driver, I&#x00B2;C, QFN-60

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/led_matrix/qfn_60/issi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4RWTGQ`** or the three words **kidney blame control**.






## Drawing and model handoff

- **assembly** — Join all ground pads. Check R_EXT and decoupling, power budget and thermal vias. Confirm production drawing before release.
- **board evidence** — Rank 141. Both 61-land boards use 0.40 pitch and ground 36, 55 and THERMAL. Existing EP 5.1 mm differs. Check VCC and ADDR straps, interrupt and shutdown population.
- **dimensions** — 7.00 &#x00B1;0.10 mm square, thickness 0.70&#x2013;0.80 mm. EP 4.95&#x2013;5.55 mm, midpoint illustrated.
- **land pattern** — Page 21, 6.05 mm inner span and 0.74 &#x00D7; 0.22 mm pads. Ground land 5.40 mm. Nine 1.4 mm stencil squares, 60.5% coverage, confirm paste process.
- **marking** — https://cdn-shop.adafruit.com/970x728/5201-09.jpg shows 3741 with a trailing glyph and a separate trace line. Use only 3741 with index at lower left when read. Suffix and lot omitted. Page 20 confirms index.
- **model reference** — Nominal Rev 0B drawing, simplified terminal shapes, etched dot and central paddle. Legend limited to photographed family digits.
- **orientation** — Pin 1 CS34 upper left, pads counterclockwise. Thermal pad 61 grounded.
- **package reference** — ISSI 60-lead QFN with EP61 tied to GND.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ISSI |
| OOMP ID | `electronic_ic_driver_led_matrix_qfn_60_issi_is31fl3741_qfls4_tr` |
| Type | IC |
| Package / style | qfn 60 |
| Outline | 7 &#x00D7; 7 mm |
| Documented pins | 61 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channels | 351 |
| Interface | I&#x00B2;C |
| Supply voltage | 2.7 to 5.5 V |
| Temperature | -40 to +125 &#x00B0;C |





## Engineering drawings


[![ISSI IS31FL3741-QFLS4-TR 39 &#x00D7; 9 matrix LED driver, I&#x00B2;C, QFN-60 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 5.25 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.4 mm |
| Length | 7 mm |
| Width | 7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IS31FL3741-QFLS4-TR` |
| JLCPCB | [`C2678817`](https://jlcpcb.com/partdetail/C2678817) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CS34 | output |
| 2 | CS35 | output |
| 3 | CS36 | output |
| 4 | CS37 | output |
| 5 | CS38 | output |
| 6 | CS39 | output |
| 7 | INTB | open_collector |
| 8 | ADDR | input |
| 9 | SDA | bidirectional |
| 10 | SCL | input |
| 11 | SDB | input |
| 12 | GND | power_in |
| 13 | R_EXT | passive |
| 14 | AVCC | power_in |
| 15 | PVCC | power_in |
| 16 | SW1 | output |
| 17 | SW2 | output |
| 18 | SW3 | output |
| 19 | SW4 | output |
| 20 | SW5 | output |
| 21 | SW6 | output |
| 22 | SW7 | output |
| 23 | SW8 | output |
| 24 | SW9 | output |
| 25 | PVCC | power_in |
| 26 | CS1 | output |
| 27 | CS2 | output |
| 28 | CS3 | output |
| 29 | CS4 | output |
| 30 | CS5 | output |
| 31 | CS6 | output |
| 32 | CS7 | output |
| 33 | CS8 | output |
| 34 | CS9 | output |
| 35 | CS10 | output |
| 36 | GND | power_in |
| 37 | CS11 | output |
| 38 | CS12 | output |
| 39 | CS13 | output |
| 40 | CS14 | output |
| 41 | CS15 | output |
| 42 | CS16 | output |
| 43 | CS17 | output |
| 44 | CS18 | output |
| 45 | CS19 | output |
| 46 | CS20 | output |
| 47 | CS21 | output |
| 48 | CS22 | output |
| 49 | CS23 | output |
| 50 | CS24 | output |
| 51 | CS25 | output |
| 52 | CS26 | output |
| 53 | CS27 | output |
| 54 | CS28 | output |
| 55 | GND | power_in |
| 56 | CS29 | output |
| 57 | CS30 | output |
| 58 | CS31 | output |
| 59 | CS32 | output |
| 60 | CS33 | output |
| 61 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ISSI preliminary Rev 0B, 2017. Pin functions p. 3, order p. 4 and QFN drawing and land pattern pp. 20&#x2013;21. Adafruit 5201 front photo for marking.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_led_matrix_qfn_60_issi_is31fl3741_qfls4_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `led_matrix` |
| 5 | `qfn_60` |
| 14 | `issi` |
| 15 | `is31fl3741_qfls4_tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_led_matrix_qfn_60_issi_is31fl3741_qfls4_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_led_matrix_qfn_60_issi_is31fl3741_qfls4_tr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_led_matrix_qfn_60_issi_is31fl3741_qfls4_tr)



[Browse this category](../../navigation/electronic/ic/driver/led_matrix/qfn_60/issi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).