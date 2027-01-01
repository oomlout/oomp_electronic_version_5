# UDE RB1-125BAG1A RJ45 10/100BASE-T jack with magnetics and green and yellow LEDs, tab down

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/rj45/8p8c/through_hole/right_angle/magnetics/gold_flash/ude/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`Z575XY`** or the three words **boil chuckle immense**.






## Drawing and model handoff

- **assembly** — Verify R4, R5 and R6 continuity, PHY centre tap bias, shield bonding and LED current limiting before substitution. R4&#x2013;R6 remain passive placeholders.
- **board evidence** — Rank 99. Adafruit X1 twice. After 2.032 mm legacy offset, rows, locks and LEDs align. Old holes are 3.20 mm lock, 1.60 shield and 1.00 LED. Pins 4 and 5 grounded and 6 routed, while UDE omits R4&#x2013;R6 from the circuit. Do not assume equivalent internals.
- **dimensions** — Shell 15.75 &#x00D7; 21.78 mm, seated 13.35 mm. Nominal 1 mm side and upper spring rise and 3.35 mm projecting locks included in envelope.
- **land pattern** — PDF p. 3, component view. Origin between 3.25 mm NPTH locks. 0.90 mm plated signal and LED holes, 1.50 mm shield holes and 11.43 mm lock spacing. Check front panel and edge clearance.
- **marking** — UDE on shield, PDF p. 2 top view. Rotate 90 degrees CCW to bring entry to bottom. Simplified lettering. Omit back part/date field and unverified reseller text.
- **model reference** — Drawing PDF p. 2. Recessed opening, eight fingers, unlit LED windows, split posts and spring strips. Simplified latch, lettering, tabs and spring curvature. Internal windings omitted.
- **orientation** — Entry toward +Y on board. R1 to R8 numbered 1 to 8. Front left green LED L4 cathode 9 and L3 anode 10. Right yellow L2 cathode 11 and L1 anode 12.
- **package reference** — Black right-angle jack. Stainless shield, gold flash contacts, tin tails. Confirm actual UDE supply separately from reseller attribution.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | UDE |
| OOMP ID | `electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a` |
| Type | Connector |
| Package / style | rj45 |
| Outline | 17.75 &#x00D7; 21.78 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Durability | 2500 cycles |
| Inductance | 350 &#x00B5;H minimum at 100 kHz 0.1 V and 8 mA DC bias |
| Interface | 10/100BASE-T, shared centre tap, 1:1 |
| Isolation | 1500 VAC for 60 s per section 3.6 |
| Operating temperature | 0 to 70 &#x00B0;C |





## Engineering drawings


[![UDE RB1-125BAG1A RJ45 10/100BASE-T jack with magnetics and green and yellow LEDs, tab down A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 1.27 mm |
| Height | 17.7 mm |
| Length | 17.75 mm |
| Lock Length | 3.35 mm |
| Seated Height | 13.35 mm |
| Shell Width | 15.75 mm |
| Width | 21.78 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RB1-125BAG1A` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | TD+ | passive |
| 2 | TD- | passive |
| 3 | CT | passive |
| 4 | R4 | passive |
| 5 | R5 | passive |
| 6 | R6 | passive |
| 7 | RD+ | passive |
| 8 | RD- | passive |
| 9 | L4_G_K | passive |
| 10 | L3_G_A | passive |
| 11 | L2_Y_K | passive |
| 12 | L1_Y_A | passive |
| SH | SHIELD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://jlcpcb.com/partdetail/WIZNET-RB1125BAG1A/C910370)



UDE specification RB1111-00, 2009-08-27. PDF pp. 1&#x2013;3 order, views and layout, pp. 5&#x2013;6 finish and ratings, pp. 7&#x2013;8 schematic and transformer tests. C910370 hosted under WIZNET with UDE drawing.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `rj45` |
| 4 | `8p8c` |
| 5 | `through_hole` |
| 6 | `right_angle` |
| 7 | `magnetics` |
| 8 | `gold_flash` |
| 14 | `ude` |
| 15 | `rb1_125bag1a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a)



[Browse this category](../../navigation/electronic/connector/rj45/8p8c/through_hole/right_angle/magnetics/gold_flash/ude/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).