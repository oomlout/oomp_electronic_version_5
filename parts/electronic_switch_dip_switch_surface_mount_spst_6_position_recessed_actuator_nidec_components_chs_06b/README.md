# Nidec CHS-06B six-position 1.27 mm recessed SPST DIP switch

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/dip_switch/surface_mount/spst/6_position/recessed_actuator/nidec_components/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7X3TSZ`** or the three words **slab shallow clean**.






## Drawing and model handoff

- **assembly** — Candidate for generic DIP1. Confirm gallery orientation, stencil and load range at VSET. Select one pole as directed with power removed, verify negotiated output before connection.
- **board evidence** — Adafruit USB Type C PD switchable DIP1. All lower ends grounded. Pole 1 open, 2&#x2013;5 select 18, 14, 10 and 6 k&#x03A9; to HUSB238 VSET via R7, R6, R2, R1. Pole 6 directly grounds VSET.
- **dimensions** — 9.2 &#x00D7; 5.4 body, 8.0 over leads. 2.5 max height. Nominal lead section 0.4 &#x00D7; 0.15.
- **land pattern** — KiCad 1.60 &#x00D7; 0.76 on 7.62 rows versus drawing 1.27 &#x00D7; 0.76 on 7.62 rows. Source rotated 1.27 &#x00D7; 0.76 on 7.70 rows. Pitch matches.
- **marking** — C6533897 shows ON upper left and digits 1 to 6 along bottom, printed in amber. Model these as physical lettering. Omit variable date at upper right per p.8.
- **model reference** — KiCad STEP available for ECAD. Display uses separate legend geometry, amber sliders, all off and no protective film. Slot and bend profile estimated.
- **orientation** — Rotate KiCad footprint 90&#x00B0; counterclockwise for source plan. Position 1 left, ON towards top. Lower row pins 1&#x2013;6 to nOFF and upper row 12&#x2013;7 to nON. Close n to 13&#x2212;n.
- **package reference** — Page 8 CHS-06B, not J-hook A or non-washable B1. PPS body, polyamide sliders.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nidec Components |
| OOMP ID | `electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b` |
| Type | Switch |
| Package / style | dip switch |
| Outline | 9.2 &#x00D7; 8.0 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance max mohm | 50 |
| Contacts | Six isolated SPST, gold plated copper alloy |
| Load life cycles | 2000 |
| Minimum load | 1 &#x00B5;A at 20 mV DC |
| Non switching | 100 mA at 50 V DC |
| Operating temperature c | -40 to +85 |
| Switching | 100 mA at 6 V DC or 25 mA at 24 V DC |





## Engineering drawings


[![Nidec CHS-06B six-position 1.27 mm recessed SPST DIP switch A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 5.4 mm |
| Height | 2.5 mm |
| Length | 9.2 mm |
| Pitch | 1.27 mm |
| Row Pitch | 7.62 mm |
| Stroke | 0.6 mm |
| Width | 8.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CHS-06B` |
| JLCPCB | [`C6533897`](https://jlcpcb.com/partdetail/C6533897) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SW1A | passive |
| 2 | SW2A | passive |
| 3 | SW3A | passive |
| 4 | SW4A | passive |
| 5 | SW5A | passive |
| 6 | SW6A | passive |
| 7 | SW6B | passive |
| 8 | SW5B | passive |
| 9 | SW4B | passive |
| 10 | SW3B | passive |
| 11 | SW2B | passive |
| 12 | SW1B | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



CHS half-pitch series pp.1&#x2013;3,8,11. Family PDF retrieved for another position count, CHS-06B specifically listed and dimensioned. Washable with seal tape, gull wing, bulk bag. Exact photo C6533897.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `dip_switch` |
| 4 | `surface_mount` |
| 5 | `spst` |
| 6 | `6_position` |
| 7 | `recessed_actuator` |
| 14 | `nidec_components` |
| 15 | `chs_06b` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b.kicad_mod) |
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
| **Sw dip spstx06 slide copal chs-06b w7.62mm p1.27mm** | — | [STEP](data/kicad_models/Button_Switch_SMD.3dshapes/SW_DIP_SPSTx06_Slide_Copal_CHS-06B_W7.62mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b)



[Browse this category](../../navigation/electronic/switch/dip_switch/surface_mount/spst/6_position/recessed_actuator/nidec_components/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).