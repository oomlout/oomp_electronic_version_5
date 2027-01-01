# HanRun HR861153C 10/100BASE-TX PoE magnetic jack, yellow and green LEDs

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/rj45/8p8c/through_hole/right_angle/poe/hanrun/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4Q9LEF`** or the three words **junior review region**.






## Drawing and model handoff

- **assembly** — Hold for footprint review. Revise LED and shield holes before use. Check isolation, external LED resistors, PoE load and board edge. Never assign the other named part on shared description alone.
- **board evidence** — Three CONN-16253 boards. Pins 1-7, 9-14 agree by function, S1 and S2 grounded to GND-ISO. Unused pin 8 also tied to GND-ISO in layout. LED drill 0.90 below 1.02, shell pitch 15.75 not 15.49.
- **dimensions** — 16 wide by 21.60 max by 13.95 max. With springs 17.98 &#x00B1;0.50 wide and 15.21 &#x00B1;0.50 above board. Tails 3.05 min.
- **land pattern** — P. 2. Nine 0.89 holes, omit 8. Four 1.02 LED holes, two 1.63 shields 15.49 apart and two 3.25 NPTH. Copper diameters chosen for annulus. Flange 10.92 forward of posts.
- **marking** — HanRun and HR861153C on shield per p. 2 top view and https://assets.lcsc.com/images/lcsc/900x900/20240116_HANRUN-Zhongshan-HanRun-Elec-HR861153C_C19724782_front.jpg (plain type, omit date and agency marks).
- **model reference** — Drawing p. 2. Display entry at -Y. Interpret depth and body height at maximum, tail length at minimum, post shapes and spring profiles approximate.
- **orientation** — P. 2 mounting view rotated 180 degrees for entry at positive PCB Y. Looking into port, yellow left anode 11 and green right anode 13. Pair polarity follows dotted ends 1 and 3.
- **package reference** — Tab down, integrated magnetics and rectifier. No equivalence asserted to LPJ0284GDNL.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | HanRun |
| OOMP ID | `electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c` |
| Type | Connector |
| Package / style | rj45 |
| Outline | 17.98 &#x00D7; 21.6 mm |
| Documented pins | 15 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | 10/100BASE-TX 1CT:1CT, IEEE 802.3af, rectified PoE outputs |
| Isolation | 1500 Vrms 1 minute 0.5 mA P1+P6 to J2+J3 |
| Led | 585 nm yellow and 568 nm green, 1.8 to 2.8 V at 20 mA |
| Ocl | 350 &#x00B5;H minimum at 100 kHz 100 mV with 8 mA DC |





## Engineering drawings


[![HanRun HR861153C 10/100BASE-TX PoE magnetic jack, yellow and green LEDs A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 13.95 mm |
| Body Width | 16.0 mm |
| Height | 18.26 mm |
| Length | 17.98 mm |
| Post Pitch | 11.43 mm |
| Tail Length | 3.05 mm |
| Width | 21.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `HR861153C` |
| JLCPCB | [`C19724782`](https://jlcpcb.com/partdetail/C19724782) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | TD+ | passive |
| 2 | TD- | passive |
| 3 | RD+ | passive |
| 4 | TCT | passive |
| 5 | RCT | passive |
| 6 | RD- | passive |
| 7 | GND | passive |
| 9 | V+ | passive |
| 10 | V- | passive |
| 11 | YLW+ | passive |
| 12 | YLW- | passive |
| 13 | GRN+ | passive |
| 14 | GRN- | passive |
| S1 | SHLD1 | passive |
| S2 | SHLD2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



HanRun HR861153C Rev 00 pp. 1-2. P8 NC internally, physically absent per p. 2. LCSC C19724782 listing confirms marking.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c)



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
| 7 | `poe` |
| 14 | `hanrun` |
| 15 | `hr861153c` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c)



[Browse this category](../../navigation/electronic/connector/rj45/8p8c/through_hole/right_angle/poe/hanrun/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).