# WAGO 2060-403/998-404, 3-pole 4 mm horizontal push-in SMT terminal block, light grey

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/terminal_block/4_mm/surface_mount/3_pin/right_angle_push_in/wago/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7CTWCX`** or the three words **route enough celery**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify push direction, paired joints, shortened land offsets and wiring ratings. Apply board-level relay and spacing limits.
- **board evidence** — Rank 1028. Adafruit mini relay X5 original EAGLE schematic and board both specify 2060-403/998-404. Library device maps P1.1/P1.2 to L1.1/L1.2, similarly 2 and 3, resolving naming discrepancy. Paired lands route NC, COM and NO at 4 mm pitch. Existing 2060-452 has two positions. L1.2 and L2.2 have original X &#x2212;4.525 mm versus &#x2212;4.625 mm at L3.2. New pattern uses &#x2212;4.625 mm throughout per p. 2.
- **dimensions** — 13.1 mm overall depth including tabs, 11.5 mm housing, 11.9 mm wide, 4.5 mm high. Three wire entries at 4 mm pitch.
- **land pattern** — Page 2 rotated 180&#x00B0; about Z. Pads 6 &#x00D7; 2 at entry side and 3.5 &#x00D7; 2 mm at rear on 9.25 mm centres, 14 mm total span. Both lands common per pole.
- **marking** — Page 2 photograph does not resolve the exact moulded legend. No lettering in display.
- **model reference** — WAGO pp. 1&#x2013;2 with simplified funnels, springs, push keys, tin tabs and fillets. Colour indicative.
- **orientation** — Wire entry from right along negative X, buttons above, L1 upper row in PCB top view following EAGLE. No intrinsic polarity.
- **package reference** — WAGO 2060 series p. 2 three-pole drawing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | WAGO |
| OOMP ID | `electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404` |
| Type | Connector |
| Package / style | terminal block |
| Outline | 13.1 &#x00D7; 11.9 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Conductors | 0.20&#x2013;0.75 mm&#x00B2; solid or fine stranded, 24&#x2013;18 AWG |
| Contacts | Tin plated. Two tails per pole. |
| Insulation | Glass reinforced PPA, UL 94 V0, &#x2212;35 &#x00B0;C to +105 &#x00B0;C |
| Nominal voltage v iec overvoltage iii pollution 2 | 160 |
| Rated current a | 9 |
| Strip length mm | 6&#x2013;7 |
| Voltage ratings | 2.5 kV surge. 250 V under UL 1977. |





## Engineering drawings


[![WAGO 2060-403/998-404, 3-pole 4 mm horizontal push-in SMT terminal block, light grey A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Light grey, 750 pieces per reel.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 4.5 mm |
| Length | 13.1 mm |
| Pitch | 4 mm |
| Poles | 3 mm |
| Width | 11.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `2060-403/998-404` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | L1 | passive |
| 2 | L2 | passive |
| 3 | L3 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.tme.eu/en/details/2060-403_0998-404/led-connectors/wago/2060-403-998-404/)



WAGO 2060 series via TME. Ratings, materials and conductor data p. 1. Exact 2060-403/998-404 order, photograph, outline and land pattern p. 2 right column.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `terminal_block` |
| 4 | `4_mm` |
| 5 | `surface_mount` |
| 6 | `3_pin` |
| 7 | `right_angle_push_in` |
| 14 | `wago` |
| 15 | `2060_403_998_404` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404)



[Browse this category](../../navigation/electronic/connector/terminal_block/4_mm/surface_mount/3_pin/right_angle_push_in/wago/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).