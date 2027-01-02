# ST LSM6DSOXTR six-axis accelerometer and gyroscope with machine learning core, LGA-14L

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/inertial_measurement_unit_6_axis/lga_14/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9W9DIT`** or the three words **world admit possible**.






## Drawing and model handoff

- **assembly** — Place a 100 nF filter at each supply. For Mode 1 tie SDx and SCx to VDDIO or GND, leave OCS_Aux open, SDO_Aux high or open. Check CS strap and SA0 address.
- **board evidence** — Rank 42. Six 3.3 V rail pairs. Four layouts match nominal centres, two use 0.45 mm pads at X &#x00B1;1.175. Two have open CS and one with CS high has both SDx and SCx open. Verify interface and external strapping against table 1 before assigning.
- **dimensions** — 3.00 &#x00D7; 2.50 &#x00B1;0.10 mm, 0.83 typical and 0.86 mm maximum height. 0.475 &#x00D7; 0.25 mm terminals inset 0.10 mm.
- **land pattern** — KiCad 0.625 &#x00D7; 0.35 lands. Signal centres match ST nominal terminal positions. Verify mask and paste.
- **marking** — S4 confirmed by ST technical moderator Peter Bensch, 25 February 2026, https://community.st.com/mems-sensors-48/help-with-top-marking-code-for-lsm6dsoxtr-163185. JLC C481766 photo https://rs.jlcpcb.com/smt-static/inner/image/component/8821924900256727040-C481766/C481766-%E7%99%BD.jpg supports top-left dot but text alignment and size are illustrative. Omit matrix and YWW date.
- **model reference** — Figure 28 nominal geometry, including pin-one terminal bevel. Layer split and finishes illustrative.
- **orientation** — Top view p. 175 with pin 1 upper left, four contacts down the left side. Use p. 7 for axis directions.
- **package reference** — LGA-14L, 3 mm along X. TR selects tape and reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr` |
| Type | IC |
| Package / style | lga 14 |
| Outline | 3.0 &#x00D7; 2.5 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C or I3C with CS high, SPI with CS low |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Range | &#x00B1;2/4/8/16 g and &#x00B1;125/250/500/1000/2000 degrees per second |
| Supply | 1.71 to 3.6 V VDD, 1.62 to 3.6 V VDDIO |





## Engineering drawings


[![ST LSM6DSOXTR six-axis accelerometer and gyroscope with machine learning core, LGA-14L A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.83 mm |
| Length | 3.0 mm |
| Maximum Height | 0.86 mm |
| Terminal Pitch | 0.5 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LSM6DSOXTR` |
| JLCPCB | [`C481766`](https://jlcpcb.com/partdetail/C481766) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDO/SA0 | bidirectional |
| 2 | SDx | bidirectional |
| 3 | SCx | bidirectional |
| 4 | INT1 | output |
| 5 | VDDIO | power_in |
| 6 | GND | power_in |
| 7 | GND | power_in |
| 8 | VDD | power_in |
| 9 | INT2/DEN | bidirectional |
| 10 | OCS_Aux | input |
| 11 | SDO_Aux | output |
| 12 | CS | input |
| 13 | SCL/SPC | input |
| 14 | SDA/SDI/SDO | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DS12814 Rev 3, ordering and ranges p. 1, pinout and modes pp. 7&#x2013;9, electrical table 3 p. 13, package figure 28 p. 175. Fixed S4 from ST technical moderator as cited in marking.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `inertial_measurement_unit_6_axis` |
| 5 | `lga_14` |
| 14 | `stmicroelectronics` |
| 15 | `lsm6dsoxtr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr.kicad_mod) |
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
| **Lga-14 3x2.5mm p0.5mm layoutborder3x4y** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr)



[Browse this category](../../navigation/electronic/ic/sensor/inertial_measurement_unit_6_axis/lga_14/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).