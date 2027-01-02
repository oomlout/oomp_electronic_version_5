# Texas Instruments LMD18201T/NOPB 3 A motor H-bridge, staggered TO-220-11

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/h_bridge_motor/to_220_11/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7YD5PR`** or the three words **slim valley keen**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify ground partition, thermal tab and driver load. Do not map an alternate current sense pin to SGND.
- **board evidence** — U$1 on sparkfun_lmd1820x_breakout_spark_fun_lmd1820x_breakout. LMD1820X TO220 11 leads staggered at 1.70 pitch, 5.08 row spacing. Bootstraps 1/11, outputs 2/10, DIR/BRK/PWM 3/4/5, power 6, PGND 7, SGND 8, thermal flag 9.
- **dimensions** — NDJ0011B p. 16. Free body on tab, width 20.02 and thickness 4.50 mm. Overall 24.79 includes 2.79 hole offset and 22.00 to tips. Display height includes staggered leads. Shoulder radii, lead bends and mold relief illustrative.
- **land pattern** — 1.70 mm pitch staggered 5.08 mm, odd pins forward. Max 1.09 by 0.46 lead diagonal 1.19 mm exceeds KiCad 1.00 and legacy 1.10 drills. Custom engineering choice 1.35 mm drill and 2.10 copper. Verify finished fit, trace currents and heatsink.
- **marking** — P. 14 order table gives LMD18201T P+. Illustrative placement on front, no trace codes.
- **model reference** — NDJ0011B p. 16. Free body on tab, width 20.02 and thickness 4.50 mm. Overall 24.79 includes 2.79 hole offset and 22.00 to tips. Display height includes staggered leads. Shoulder radii, lead bends and mold relief illustrative.
- **orientation** — Front view with tab above, pin 1 left, pin 11 right. Odd pins in forward row as on source. Display rotated 90 degrees CCW.
- **package reference** — TO 220 11


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb` |
| Type | IC |
| Package / style | to 220 11 |
| Outline | 24.79 &#x00D7; 20.02 mm |
| Documented pins | 11 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Continuous current | Up to 3 A with adequate thermal design |
| Grounding | Tab tied to PGND pin 7. Pin 8 signal return. Keep pin 7 within -1 to +0.5 V relative to pin 8. |
| Input voltage | 12 to 55 V |
| Junction temperature | -40 to +125 C |
| Thermal flag | Active low at 145 C typical |





## Engineering drawings


[![Texas Instruments LMD18201T/NOPB 3 A motor H-bridge, staggered TO-220-11 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Thickness | 4.5 mm |
| Height | 9.575 mm |
| Lead Pitch | 1.7 mm |
| Length | 24.79 mm |
| Mounting Hole Diameter | 3.81 mm |
| Row Spacing | 5.08 mm |
| Width | 20.02 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LMD18201T/NOPB` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BS1 | passive |
| 2 | OUT1 | output |
| 3 | DIR | input |
| 4 | BRAKE | input |
| 5 | PWM | input |
| 6 | VS | power_in |
| 7 | PGND/SENSE | power_in |
| 8 | SGND | power_in |
| 9 | ~{TF} | output |
| 10 | OUT2 | output |
| 11 | BS2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.ti.com/product/LMD18201)



TI SNVS092D pp. 2&#x2013;3, 7, 12, 14 and 16. Pin 8 SGND identifies LMD18201 variant, NDJ0011B.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `h_bridge_motor` |
| 5 | `to_220_11` |
| 14 | `texas_instruments` |
| 15 | `lmd18201t_nopb` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb)



[Browse this category](../../navigation/electronic/ic/driver/h_bridge_motor/to_220_11/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).