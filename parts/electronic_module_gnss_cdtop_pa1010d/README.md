# CDTop PA1010D GNSS receiver with integrated patch antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gnss/cdtop/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`36GZGA`** or the three words **fabric view cycle**.






## Drawing and model handoff

- **assembly** — Keep all traces and vias clear of antenna feed, verify ground and sky clearance. Check supply ripple, backup source and wake bias.
- **board evidence** — Adafruit Mini GPS X1 1/2 SDA/SCL, 3 1PPS, 4 TXO, 5 RXI_3V, 6 reset, 7 GND, 8 WAKEUP, 9 VBACKUP, 10 3.3V. All ten pads and hole match.
- **dimensions** — 10 &#x00D7; 10, 6.8 overall with 0.3 bottom feed projection. Package tolerance &#x00B1;0.2. Pad layout &#x00B1;0.1.
- **land pattern** — X1 copper 1.20 &#x00D7; 0.80 at &#x00B1;4.75 on y &#x2212;3.85, &#x2212;2.25, 0.65, 2.25, 3.85. P. 11 shows castellation widths. &#x00D8;3 NPTH at (0,&#x2212;0.5) clears &#x00D8;1.2 feed.
- **marking** — Adafruit 4415 image rotated 180 degrees gives PA1010D below feed and black dot by SDA as on p. 12. Omit logo and serial.
- **model reference** — Stack per p. 10 with offset per p. 11. Castellations, feed fillet, ink and ceramic finishes illustrative.
- **orientation** — Top view pin 1 SDA upper left. Offset feed 4.5 from top. Board X1 rotated 180 degrees.
- **package reference** — CDTop PA1010D as listed by manufacturer and printed on module. CD- prefix on data sheet. Exclude complete breakout.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | CDTop Technology |
| OOMP ID | `electronic_module_gnss_cdtop_pa1010d` |
| Type | Module |
| Package / style | gnss |
| Outline | 10.0 &#x00D7; 10.0 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backup | 2.0&#x2013;4.3 V |
| Interface | UART, I2C slave, 2.8 V CMOS 1PPS |
| Receiver | MT3333 GPS, GLONASS, Galileo |
| Supply | 3.0&#x2013;4.3 V, typical 3.3 V, ripple below 50 mVpp |





## Engineering drawings


[![CDTop PA1010D GNSS receiver with integrated patch antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Height | 4.0 mm |
| Board Hole Diameter | 3.0 mm |
| Height | 6.8 mm |
| Hole Offset Toward Top | 0.5 mm |
| Length | 10.0 mm |
| Pcb Thickness | 0.6 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PA1010D` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | I2C_SDA | bidirectional |
| 2 | I2C_SCL | input |
| 3 | 1PPS | output |
| 4 | TX | output |
| 5 | RX | input |
| 6 | ~{RESET} | input |
| 7 | GND | power_in |
| 8 | WAKE-UP | input |
| 9 | VBACKUP | power_in |
| 10 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.cdtop-tech.com/products/pa1010d)



CD-PA1010D V.03 pp. 10&#x2013;14. Adafruit 4415 photo https://cdn-shop.adafruit.com/970x728/4415-11.jpg in queue/301_600/evidence/527/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gnss_cdtop_pa1010d)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gnss` |
| 14 | `cdtop` |
| 15 | `pa1010d` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gnss_cdtop_pa1010d.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gnss_cdtop_pa1010d.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gnss_cdtop_pa1010d)



[Browse this category](../../navigation/electronic/module/gnss/cdtop/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).