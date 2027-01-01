# 4UCON 15882 push-push microSD socket with card detect

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/micro_sd/surface_mount/8_pin/push_push_card_detect/4ucon_technology/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7EL7ET`** or the three words **saddle excite model**.






## Drawing and model handoff

- **assembly** — Hold assembly for switch continuity, shell grounding, pin 2 overlap and board edge clearance. Check card positions 5.30 out, 1.60 locked and 0.60 pushed. Confirm installed revision and access before assigning.
- **board evidence** — 22 sites with two CONN code spellings. Two cite PRT-00127. Same pad sizes, mirrored or translated coordinates. Board pin 1 offset 4.66 vs 4.65, CS at 10.30 vs 10.50 from rear board datum. CD1 maps to 9, CD2 to 10. Some sites tie detect to ground or leave shell floating. Legacy libraries warn against old socket. No automatic replacement.
- **dimensions** — 14.05 across mouth &#x00D7; 15.25 deep &#x00D7; 1.85 high. Zero standoff. Eight 1.1 pitch signal lands, two detect and two ground lands.
- **land pattern** — Sheet 2. Ground centres separated 13.15 and staggered 1.00. Pin 1 at 4.65 from left ground. 0.8 &#x00D7; 1.5 lands staggered by 0.20. CD 1.8 &#x00D7; 1.4 on 5.70 centres. Use left ground as registration datum. Body offset estimated from board outline, check before fabrication.
- **marking** — No fixed top text on sheet 1 or PRT-00127 listing photo. Keep plain metal shell. Underside and production marks unverified.
- **model reference** — Sheet 1 and product photo. Steel cover, two inspection windows, formed springs, black LCP and selective gold. Mouth relief, folds, latch and interior illustrative. No moving mechanism.
- **orientation** — Sheet 2 PCB view with card entry at top (negative KiCad Y), pin 1 leftmost signal, 9 right and 10 left at rear. SH repeated at mouth. Retain both detect terminals. Drawing shows closed to ground empty, open inserted.
- **package reference** — 4UCON drawing number 15882, SparkFun PRT-00127. Internal contacts with push-push ejector. Existing generic external-pin part and Hirose DM3D-SF push-pull have different geometry.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | 4UCON Technology |
| OOMP ID | `electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882` |
| Type | Connector |
| Package / style | micro sd |
| Outline | 14.05 &#x00D7; 15.25 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact current a | 0.5 |
| Contact resistance | 100 m&#x03A9; maximum |
| Detect | CD connected to ground without card, opens on insertion. Check pins 9 and 10 against shell on sample. |
| Durability | 10,000 cycles |
| Operating temperature | &#x2212;25 to 85 &#x00B0;C |





## Engineering drawings


[![4UCON 15882 push-push microSD socket with card detect A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Card Lock Position | 1.6 mm |
| Card Push In | 0.6 mm |
| Card Push Out | 5.3 mm |
| Height | 1.85 mm |
| Length | 14.05 mm |
| Pitch | 1.1 mm |
| Width | 15.25 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `15882` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DAT2 | passive |
| 2 | CD/DAT3 | passive |
| 3 | CMD | passive |
| 4 | VDD | passive |
| 5 | CLK | passive |
| 6 | VSS | passive |
| 7 | DAT0 | passive |
| 8 | DAT1 | passive |
| 9 | CD9 | passive |
| 10 | CD10 | passive |
| SH | SHIELD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/microsd-socket-for-transflash.html)



4UCON 15882 Rev A1, file 724, via SparkFun PRT-00127. Sheet 1 outline, ratings and materials, sheet 2 card travel, circuit and recommended PCB, sheet 3 packing. Photo and listing archived under queue/601_1100/evidence/603/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `micro_sd` |
| 4 | `surface_mount` |
| 5 | `8_pin` |
| 6 | `push_push_card_detect` |
| 14 | `4ucon_technology` |
| 15 | `15882` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882)



[Browse this category](../../navigation/electronic/connector/micro_sd/surface_mount/8_pin/push_push_card_detect/4ucon_technology/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).