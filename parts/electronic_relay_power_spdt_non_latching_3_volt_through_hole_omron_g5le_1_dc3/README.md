# Omron G5LE-1 DC3 SPDT power relay, 3 V coil

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/relay/power/spdt/non_latching/3_volt/through_hole/omron/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9RRQ7A`** or the three words **whip ill tonight**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm coil tolerance and driver dissipation at 3.3 V, offset of pad 1, flyback path, load rating, isolation, creepage and clearance. Obsolete candidate, original board does not identify the coil suffix.
- **board evidence** — U$1 on adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing. G5LE-1 five 1.30 drills. Pad 1 common, coil 2 to 3.3 V and 5 switched, contacts 3 NO and 4 NC per Omron p. 2. Rows 12.0 mm apart and coil to contact 12.2 mm. Original pad 1 sits 0.25 mm off row midpoint.
- **dimensions** — Omron p. 2 standard G5LE-1 maximum body envelope 22.5 by 16.5 by 19.0. 3.50 lead reach yields 22.50 overall. Feet, blade profiles and corner details approximate for display.
- **land pattern** — P. 2 &#x00D8;1.30 holes, 12.00 row spacing, 2.00 common to coil offset then 12.20 to contacts. KiCad rotated 90&#x00B0; to match the board except the 0.25 mm common terminal offset.
- **marking** — P. 1 requires voltage written as 3 VDC on case. Show only that fixed voltage. Placement and cover colour illustrative. Omit approvals, maker logo and date.
- **model reference** — Omron p. 2 standard G5LE-1 maximum body envelope 22.5 by 16.5 by 19.0. 3.50 lead reach yields 22.50 overall. Feet, blade profiles and corner details approximate for display.
- **orientation** — Bottom-view terminals reflected to top. With common 1 at left, coil 2 and NO 3 below, NC 4 and coil 5 above.
- **package reference** — THROUGH HOLE


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Omron |
| OOMP ID | `electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3` |
| Type | Relay |
| Package / style | power |
| Outline | 22.5 &#x00D7; 16.5 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Coil | 3 VDC, 133 mA, 22.5 &#x03A9;. Must operate 2.25 V, must release 0.30 V per DigiKey 1815676. |
| Contacts | Non-latching SPDT. Family carry current 10 A. Family p. 1 gives 10 A at 120 VAC or 8 A at 30 VDC resistive, 5 A or 4 A inductive respectively. Confirm these limits and approvals for DC3. |
| Life cycle | Obsolete per DigiKey 1815676 |





## Engineering drawings


[![Omron G5LE-1 DC3 SPDT power relay, 3 V coil A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 19.0 mm |
| Height | 22.5 mm |
| Length | 22.5 mm |
| Row Pitch | 12.0 mm |
| Terminal Length | 3.5 mm |
| Terminal Pitch | 12.2 mm |
| Width | 16.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `G5LE-1 DC3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | COM | passive |
| 2 | COIL1 | passive |
| 3 | NO | passive |
| 4 | NC | passive |
| 5 | COIL2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/aratas-formerly-omron-components/G5LE-1-DC3/1815676)



Omron G5LE family pp. 1&#x2013;2, standard SPDT outline and contacts. This PDF lists only DC5, DC12 and DC24. DC3 order and coil data from DigiKey 1815676.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `relay` |
| 3 | `power` |
| 4 | `spdt` |
| 5 | `non_latching` |
| 6 | `3_volt` |
| 7 | `through_hole` |
| 14 | `omron` |
| 15 | `g5le_1_dc3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3.kicad_mod) |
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
| **Relay spdt omron-g5le-1** | — | [STEP](data/kicad_models/Relay_THT.3dshapes/Relay_SPDT_Omron-G5LE-1.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3)



[Browse this category](../../navigation/electronic/relay/power/spdt/non_latching/3_volt/through_hole/omron/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).