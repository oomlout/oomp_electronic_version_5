# RCH RC01812 recessed shielded RJ45 jack, 8P8C, green and yellow LEDs

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/rj45/8p8c/surface_mount/recessed_shielded/dual_led/rch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8BL1JD`** or the three words **stem demand slim**.






## Drawing and model handoff

- **assembly** — Fit check required before fabrication. Route 14 wide from board edge Y &#x2212;5 to Y +4.5 with R1 outward corner relief per p. 1. Verify finished shield slot size, annulus, clearance to relief, tab solder process and opening against actual parts. Do not assume direct fit on original PCB.
- **board evidence** — SparkFun Teensy Ethernet Adapter J2 CONN-27020 specifies RC01812 and C708645. TX 1/2, RX 3/6, pairs 4/5 and 7/8 tied separately. SH, 9 and 11 grounded. Only 12 driven. Original board uses flat shield pads and wider routed opening.
- **dimensions** — Width 16.2 &#x00B1;0.15, height 11.1 &#x00B1;0.15, overall depth 16.8 &#x00B1;0.2. Board plane 4.2 above base. Case depth 15.2 &#x00B1;0.15. See front, side and top views on sheet 1.
- **land pattern** — RCH PCB layout relative to SH row. Slots 0.7 &#x00D7; 2.2 at X &#x00B1;8. Assumed plated with 1.2 &#x00D7; 2.8 copper. Contacts span Y 7.24&#x2013;9.35 and LEDs 5.1&#x2013;8.4. Cutout belongs in board Edge.Cuts, absent from footprint.
- **marking** — Both views on C708645 show plain metal. Omit underside mould details and production codes. Yellow at viewer left, green right facing the opening.
- **model reference** — Sheet 1 and both photos. Illustrative socket cavity, shield folds, spring bends and lens detail. Display rotated 180&#x00B0; from PCB top view.
- **orientation** — PCB top view with opening up the page. 1 to 8 left to right. Green 9 K and 10 A on left, yellow 11 K and 12 A on right. Facing the jack reverses left and right. SH is one common metal enclosure.
- **package reference** — RCH RC01812 straight-through 8P8C jack. Metal shield. Latch up. Horizontal entry. Mixed SMT contacts and two slotted shield lands.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | RCH |
| OOMP ID | `electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812` |
| Type | Connector |
| Package / style | rj45 |
| Outline | 16.2 &#x00D7; 16.8 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact current a | 1.5 |
| Contact resistance max mohm | 30 |
| Contact voltage ac v | 125 |
| Contacts | Phosphor bronze |
| Housing | Black LCP |
| Insulation resistance min mohm | 500 |
| Led current ma | 20 |
| Led voltage dc v | 2 |
| Magnetics | None integrated |
| Minimum cycles | 750 |
| Shield | Nickel-plated copper alloy |





## Engineering drawings


[![RCH RC01812 recessed shielded RJ45 jack, 8P8C, green and yellow LEDs A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Opening Depth | 9.5 mm |
| Board Opening Width | 14 mm |
| Case Depth | 15.2 mm |
| Contact Pitch | 1.02 mm |
| Corner Relief Radius | 1 mm |
| Height | 11.1 mm |
| Length | 16.2 mm |
| Recess | 4.2 mm |
| Shield Pitch | 16 mm |
| Slot Length | 2.2 mm |
| Slot Width | 0.7 mm |
| Width | 16.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RC01812` |
| JLCPCB | [`C708645`](https://jlcpcb.com/partdetail/C708645) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1 | passive |
| 2 | 2 | passive |
| 3 | 3 | passive |
| 4 | 4 | passive |
| 5 | 5 | passive |
| 6 | 6 | passive |
| 7 | 7 | passive |
| 8 | 8 | passive |
| 9 | GREEN_K | passive |
| 10 | GREEN_A | passive |
| 11 | YELLOW_K | passive |
| 12 | YELLOW_A | passive |
| SH | SHIELD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



RCH RC01812 drawing dated 2022-06-10, p. 1. Recessed 4.2 mm. Recheck shield tabs and mill the board opening separately. Original J2 uses flat shield pads where RCH depicts slots.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `rj45` |
| 4 | `8p8c` |
| 5 | `surface_mount` |
| 6 | `recessed_shielded` |
| 7 | `dual_led` |
| 14 | `rch` |
| 15 | `rc01812` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812)



[Browse this category](../../navigation/electronic/connector/rj45/8p8c/surface_mount/recessed_shielded/dual_led/rch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).