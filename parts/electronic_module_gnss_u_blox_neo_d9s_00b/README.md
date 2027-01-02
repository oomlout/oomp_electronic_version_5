# u-blox NEO-D9S-00B GNSS L-band correction data receiver module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/u_blox/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9XM5IU`** or the three words **write robot pattern**.






## Drawing and model handoff

- **assembly** — Check 50 ohm feed, ground, antenna protection, SAFEBOOT strap, backup and split stencil against D9S integration manual before fabrication. Never infer M8T, M8U or M9N interchange.
- **board evidence** — Rank 342. Four named D9S values including one back-side part (mirror before rotating). Three original shared Eagle package names use slashes. RF pin 11, pins 7,22,23 at 3.3 V. Pin 16 is an output per table 3.
- **dimensions** — 16.0 x 12.2 x 2.4 typical, 0.82 PCB. Allow 0.50 mm depanel tab on one end. Display omits tabs.
- **land pattern** — Three original boards, 1.8 x 0.8 copper at &#x00B1;6.0. Inner paste 0.9 x 0.6, outer 1.2 x 0.8 meeting at &#x00B1;6.1. Differs from RF_GPS:ublox_NEO full pad paste. Source derived, not vendor approved.
- **marking** — Pp. 18-19. Label type line, fixed NEO-D9S-00B portion only, lower-left pin dot. Omit logo, revision suffix, date, serial and matrix code.
- **model reference** — P. 15 castellations 0.5 mm with 0.8 x 0.9 terminals. Shield vents, finishes and etching approximate.
- **orientation** — Viewed with marking upright, pin 1 lower left, inputs 1 to 12 along bottom. Rotate clockwise for footprint, 180 degrees from KiCad to source.
- **package reference** — NEO-D9S-00B professional grade. 24 castellations with 3 mm gap between 7 and 8, 17 and 18.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | u-blox |
| OOMP ID | `electronic_module_gnss_u_blox_neo_d9s_00b` |
| Type | Module |
| Package / style | gnss |
| Outline | 16.0 &#x00D7; 12.2 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | External active L-band antenna, VCC_RF output |
| Backup | Connect pin 22 to VCC or leave open |
| Interfaces | UART and I2C with D_SEL high or open. SPI with D_SEL low. USB. |
| Supply | 2.7 to 3.6 V |
| Usb supply | 3.0 to 3.6 V |





## Engineering drawings


[![u-blox NEO-D9S-00B GNSS L-band correction data receiver module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Castellation Diameter | 0.5 mm |
| Central Pitch | 3.0 mm |
| Height | 2.4 mm |
| Length | 16.0 mm |
| Pcb Thickness | 0.82 mm |
| Pitch | 1.1 mm |
| Width | 12.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NEO-D9S-00B` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{SAFEBOOT} | input |
| 2 | D_SEL | input |
| 3 | TXD2 | output |
| 4 | RXD2 | input |
| 5 | USB_DM | bidirectional |
| 6 | USB_DP | bidirectional |
| 7 | V_USB | power_in |
| 8 | ~{RESET} | input |
| 9 | VCC_RF | power_out |
| 10 | GND | power_in |
| 11 | RF_IN | input |
| 12 | GND | power_in |
| 13 | GND | power_in |
| 14 | ANT_OFF | output |
| 15 | ANT_DETECT | input |
| 16 | ~{ANT_SHORT} | output |
| 17 | EXTINT | input |
| 18 | SDA/~{CS} | bidirectional |
| 19 | SCL/CLK | bidirectional |
| 20 | TXD/SDO | output |
| 21 | RXD/SDI | input |
| 22 | V_BCKP | power_in |
| 23 | VCC | power_in |
| 24 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.u-blox.com/docs/UBX-18012996)



u-blox UBX-18012996 R10 pp. 7-10, 15-16, 18-19. Board pattern including separate paste shapes measured from three SparkFun original Eagle packages.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_u_blox_neo_d9s_00b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 14 | `u_blox` |
| 15 | `neo_d9s_00b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_u_blox_neo_d9s_00b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_u_blox_neo_d9s_00b.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_u_blox_neo_d9s_00b)



[Browse this category](../../navigation/electronic/module/gnss/u_blox/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).