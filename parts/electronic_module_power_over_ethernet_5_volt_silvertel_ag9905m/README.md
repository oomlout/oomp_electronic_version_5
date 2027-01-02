# Silvertel Ag9905M isolated 5 V 9 W PoE converter module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/power_over_ethernet/5_volt/silvertel/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6PWEEM`** or the three words **promote rate mountain**.






## Drawing and model handoff

- **assembly** — Check bridge, ADJ, filtering, derating, 3 mm barrier, under-module routing and land differences per pp. 4&#x2013;16 before use. No automatic assignment.
- **board evidence** — All three IC-16251 layouts use 14.20 row pitch and 13.58 inner centres. Pins 1/2 5V_RAW, 3 GND, 4 open, 5/6 PW1+, 7/8 PW1-. W5500 guide supports part, DP990X alone is ambiguous.
- **dimensions** — 21.19 x 14 carrier. 13.35 &#x00B1;0.5 assembled height. 11.38 row separation plus 2.77 each side gives 16.92 overall.
- **land pattern** — P.20. Eight 1.25 x 4.00 pads, rows 14.00 apart. Pair spacing 2.54, inner centres 13.57. No holes.
- **marking** — P.3 voltage mark 5 only. Omit WWYY and other codes. Placement and angle inferred from Ag9900M family photo p.1. Confirm orientation on purchased part.
- **model reference** — Pp. 1,20. Carrier and bent leads with approximate transformer, winding and surrounding parts. Illustration only.
- **orientation** — Top view pin 1 bottom left on land drawing. Display turned 90 degrees counterclockwise to read transformer, pin 1 lower right.
- **package reference** — Ag9900M 8 lead SMT. Standard temperature 5 V, not MT or low profile LP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Silvertel |
| OOMP ID | `electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m` |
| Type | Module |
| Package / style | power over ethernet |
| Outline | 16.92 &#x00D7; 21.19 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Isolation | 1500 V DC impulse test. Maintain at least 3 mm between sides of isolation barrier. |
| Output | 4.75 to 5.25 V. 1.8 A at 48 V input, 9 W at 25 C. Check minimum load 200 mA and derating. |
| Protocol | IEEE 802.3af PD |
| Supply | 36 to 57 V DC after external bridge, 48 V nominal |





## Engineering drawings


[![Silvertel Ag9905M isolated 5 V 9 W PoE converter module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 14.0 mm |
| Height | 13.35 mm |
| Lead Width | 0.64 mm |
| Length | 16.92 mm |
| Pcb Thickness | 1.2 mm |
| Pitch | 2.54 mm |
| Width | 21.19 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `Ag9905M` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | +VDC | power_out |
| 2 | +VDC | power_out |
| 3 | -VDC | power_in |
| 4 | ADJ | passive |
| 5 | VIN+ | power_in |
| 6 | VIN+ | power_in |
| 7 | VIN- | power_in |
| 8 | VIN- | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/micromod-ethernet-function-board---w5500-hookup-guide/all)



Silvertel Ag9900 V2.4 April 2020 pp. 1,3&#x2013;5,16,18,20. SparkFun W5500 hookup guide expressly specifies Ag9905M.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `power_over_ethernet` |
| 4 | `5_volt` |
| 14 | `silvertel` |
| 15 | `ag9905m` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m)



[Browse this category](../../navigation/electronic/module/power_over_ethernet/5_volt/silvertel/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).