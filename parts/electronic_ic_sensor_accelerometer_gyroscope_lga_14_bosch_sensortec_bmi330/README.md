# Bosch Sensortec BMI330 6-axis inertial measurement unit, LGA-14

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer_gyroscope/lga_14/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5C13GU`** or the three words **master property celery**.






## Drawing and model handoff

- **assembly** — Leave NC and underside marker isolated, avoid vias underneath. Add 100 nF bypass at pins 5 and 8. Verify CSB and SDO for bus choice, stencil coverage and orientation.
- **board evidence** — SparkFun native KiCad BMI330 U1 IC-28800. 0.45 &#x00D7; 0.25 lands on offsets 1.175 and 0.925. Pin 1 SDO, 2/3/10/11 open, 4/9 INT1/2, 5/8 3.3 V, 6/7 ground, 12 CS, 13 SCL, 14 SDA match Table 56.
- **dimensions** — Figs. 44&#x2013;45. 3.0 &#x00D7; 2.5 &#x00D7; 0.83 &#x00B1;0.04 high. 0.475 &#x00D7; 0.25 contacts inset 0.1, 0.5 pitch. Separate marker beneath pin-one corner is non-electrical.
- **land pattern** — Fig. 46 has 0.475 &#x00D7; 0.25 lands. KiCad Bosch LGA-14 extends toes 0.20 to 0.675 &#x00D7; 0.25, retains inner edges at 0.925 and 0.675.
- **marking** — P. 214 and reference.jpg show dot left of CY on upper line. Omit variable CCC below. CE is for samples. Bosch photo.jpg shows promotional artwork only.
- **model reference** — Bosch Figs. 44&#x2013;45. Model nominal contacts and height because KiCad STEP uses 0.50 long pads and 0.78 height. Index and underside marker sizes, colours and layer split approximate.
- **orientation** — SDO top left, INT1 bottom left, NC 11 top right. Keep axes consistent with Bosch section 9.
- **package reference** — BMI330 Bosch sales number 0 273 017 061. LGA-14, no board packing assumption.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330` |
| Type | IC |
| Package / style | lga 14 |
| Outline | 3.0 &#x00D7; 2.5 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C, I3C, 3- and 4-wire SPI |
| Range | Accelerometer &#x00B1;2 to &#x00B1;16 g, gyro &#x00B1;125 to &#x00B1;2000 &#x00B0;/s |
| Supply voltage | VDD 1.71 to 3.63 V, VDDIO 1.08 to 3.63 V |
| Temperature | &#x2212;40 to 105 &#x00B0;C |





## Engineering drawings


[![Bosch Sensortec BMI330 6-axis inertial measurement unit, LGA-14 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.83 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Maximum Height | 0.87 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMI330` |
| JLCPCB | [`C49277706`](https://jlcpcb.com/partdetail/C49277706) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDO | bidirectional |
| 2 | NC | no_connect |
| 3 | NC | no_connect |
| 4 | INT1 | bidirectional |
| 5 | VDDIO | power_in |
| 6 | GNDIO | power_in |
| 7 | GND | power_in |
| 8 | VDD | power_in |
| 9 | INT2 | bidirectional |
| 10 | NC | no_connect |
| 11 | NC | no_connect |
| 12 | ~{CSB} | input |
| 13 | SCx | input |
| 14 | SDx | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Bosch BST-BMI330-DS000-03 revision 1.2 pp. 1&#x2013;2, 206&#x2013;207, 212&#x2013;214 and C49277706 package photo reference.jpg in queue/301_600/evidence/596/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer_gyroscope` |
| 5 | `lga_14` |
| 14 | `bosch_sensortec` |
| 15 | `bmi330` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330.kicad_mod) |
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
| **Bosch lga-14 3x2.5mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/Bosch_LGA-14_3x2.5mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer_gyroscope/lga_14/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).