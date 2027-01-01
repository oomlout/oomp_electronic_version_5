# Hirose DM3D-SF push-pull microSD socket with normally open card detect

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/micro_sd/surface_mount/8_pin/push_pull_card_detect/hirose/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`842W5B`** or the three words **soup large horn**.






## Drawing and model handoff

- **assembly** — Verify wiring, availability, case opening and both copper exclusions before use.
- **board evidence** — Three unconnected REF** footprints. All 14 pad centres and sizes match after Y convention change with 11 mapped to SH. No schematic pin mapping or fitted order confirmed.
- **dimensions** — 11.95 wide x 11.45 deep &#x00B1;0.2 mm, height 1.55 &#x00B1;0.13. Card protrudes beyond shell.
- **land pattern** — EDC3-156814 mounting side. Eight 0.70 x 1.75 lands on 1.10 centres, two switch lands, four shell lands. Enforce both hatched no-copper zones.
- **marking** — HRS at left per p. 3. Plain letters stand in for the embossed logo. No variable markings.
- **model reference** — Exact KiCad DM3D-SF STEP. Contact finish and cover legend illustrative.
- **orientation** — Top, card enters from the bottom. Pin 1 DAT2 at right. 9=B upper left and 10=A upper right. SH common shell.
- **package reference** — DM3D-SF, right-angle push-pull. Exclude DM3AT push-push.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Hirose |
| OOMP ID | `electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_hirose_dm3d_sf` |
| Type | Connector |
| Package / style | micro sd |
| Outline | 11.95 &#x00D7; 11.45 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact current a | 0.5 |
| Detect | A to B closes with card inserted |
| Durability | 5000 cycles |
| Operating temperature | -25 to +85 C including rise |
| Rated voltage | 125 V AC connector insulation rating, observe card limits |





## Engineering drawings


[![Hirose DM3D-SF push-pull microSD socket with normally open card detect A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.55 mm |
| Length | 11.95 mm |
| Pitch | 1.1 mm |
| Width | 11.45 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `DM3D-SF` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DAT2 | passive |
| 2 | DAT3/CD | passive |
| 3 | CMD | passive |
| 4 | VDD | passive |
| 5 | CLK | passive |
| 6 | VSS | passive |
| 7 | DAT0 | passive |
| 8 | DAT1 | passive |
| 9 | DET_B | passive |
| 10 | DET_A | passive |
| SH | SHIELD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/hirose-electric-co-ltd/DM3D-SF/1786510)



Hirose CL609-0025-8 DM3D-SF. Specification p. 1 and EDC3-156814 pp. 3-4. Black LCP, phosphor bronze and stainless cover.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_hirose_dm3d_sf)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `micro_sd` |
| 4 | `surface_mount` |
| 5 | `8_pin` |
| 6 | `push_pull_card_detect` |
| 14 | `hirose` |
| 15 | `dm3d_sf` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_hirose_dm3d_sf.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_hirose_dm3d_sf.kicad_mod) |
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
| **Microsd hc hirose dm3d-sf** | — | [STEP](data/kicad_models/Connector_Card.3dshapes/microSD_HC_Hirose_DM3D-SF.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_hirose_dm3d_sf)



[Browse this category](../../navigation/electronic/connector/micro_sd/surface_mount/8_pin/push_pull_card_detect/hirose/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).