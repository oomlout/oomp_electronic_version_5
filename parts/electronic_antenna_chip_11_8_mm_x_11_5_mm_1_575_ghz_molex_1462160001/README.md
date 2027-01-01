# Molex 1462160001 RHCP GNSS surface mount cube antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/antenna/chip/11_8_mm_x_11_5_mm/1_575_ghz/molex/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8Q5Q8G`** or the three words **text despair butter**.






## Drawing and model handoff

- **assembly** — AS pp. 3, 16, 19. Reference ground 100 &#x00D7; 100, 1 mm PCB, recommended minimum ground 90 &#x00D7; 90. Reserve L network, e.g. series 5.6 nH followed by shunt 0.5 pF for GPS reference only. Retune for target band, enclosure and PCB. Verify feed clearance, ground and axial ratio.
- **board evidence** — SparkFun GNSS Chip Antenna Evaluation Board Y3 R180 ANT-14307. Board archive names 1462160001 GNSS Cube. FEED4 goes directly to J3 U.FL, GND bonded, NC1&#x2013;3 isolated. No L match on this path.
- **dimensions** — Base 11.80 &#x00D7; 11.50 tapering to 11.51 &#x00D7; 11.21. Height 5.95 mm, general tolerance &#x00B1;0.05 mm.
- **land pattern** — SD p. 3 and AS fig. 7.5. Three 3.20 &#x00D7; 1.60 isolated fixing lands on 7.81 &#x00D7; 10.12 centres, FEED 1.61 &#x00D7; 1.30 and GND 1.30 &#x00D7; 1.32. Adopt SparkFun centres and numbering. Apply microstrip and clearance separately.
- **marking** — Gold antenna pattern with dark central pickup square, return channel and feed stripe, per SD p. 2 and DigiKey photo. No printed text visible.
- **model reference** — Tapered dark LCP enclosure. Display approximation of plated pattern, side wraps and contact profiles. Do not use for RF design.
- **orientation** — Component view with PCB edge at top. FEED on right near lower corner, GND on lower edge next to it. Mirror the underside view. All three NC fixing pads must stay isolated.
- **package reference** — Molex 1462160001 SD p. 1 envelope, p. 2 underside and p. 3 component side land pattern. AS p. 3 identifies the separate ground connection.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Molex |
| OOMP ID | `electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001` |
| Type | Antenna |
| Package / style | chip |
| Outline | 11.8 &#x00D7; 11.5 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency bands mhz | 1556&#x2013;1566, 1571&#x2013;1580, 1597&#x2013;1607 |
| Material | 40% mineral filled Vectra E840iLDS LCP |
| Peak gain dbi | 0.6 at 1561 MHz, 1.1 at 1575 and 1602 MHz |
| Plating | Cu 12 &#x00B5;m, Ni 2 &#x00B5;m, Au 0.1 &#x00B5;m minimum |
| Polarization | Right hand circular |
| S11 db | < &#x2212;10 |





## Engineering drawings


[![Molex 1462160001 RHCP GNSS surface mount cube antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 5.95 mm |
| Length | 11.8 mm |
| Recommended Minimum Ground Side | 90 mm |
| Reference Board Thickness | 1 mm |
| Reference Ground Side | 100 mm |
| Top Length | 11.51 mm |
| Top Width | 11.21 mm |
| Width | 11.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `1462160001` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| FEED | FEED | passive |
| GND | GND | passive |
| NC1 | SUPPORT_1 | no_connect |
| NC2 | SUPPORT_2 | no_connect |
| NC3 | SUPPORT_3 | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.molex.com/en-us/products/part-detail/1462160001)



Molex SD-146216-001 Rev B pp. 1&#x2013;3 and AS-146216-001 Rev D pp. 3, 16, 19, 24&#x2013;25. Manufacturer band data, SparkFun board archive listing and distributor photo in queue/601_1100/evidence/829.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `antenna` |
| 3 | `chip` |
| 4 | `11_8_mm_x_11_5_mm` |
| 5 | `1_575_ghz` |
| 14 | `molex` |
| 15 | `1462160001` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001)



[Browse this category](../../navigation/electronic/antenna/chip/11_8_mm_x_11_5_mm/1_575_ghz/molex/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).