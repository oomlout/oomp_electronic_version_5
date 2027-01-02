# Bosch Sensortec BMA456 16-bit triaxial accelerometer, LGA-12

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lga_12/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9M7RNC`** or the three words **wait soldier wheat**.






## Drawing and model handoff

- **assembly** — Check board land and mask alignment. Place 100 nF at each supply. Confirm CSB high and SDO address strap for I&#x00B2;C. Check auxiliary interface and sensor orientation.
- **board evidence** — SparkFun native KiCad U1 IC-29229 value and symbol BMA456. Reject stale BMA400 link. Pins 3 and 7 3.3 V, 8/9 GND, 1/2/4/5/6/10/11/12 match Bosch. Board lands 0.41 &#x00D7; 0.28 at 1.63 row spacing.
- **dimensions** — 2 &#x00D7; 2 &#x00D7; 0.65 &#x00B1;0.05 high. Contact centres at &#x00B1;0.755 on four-contact sides and &#x00B1;0.750 on two-contact sides. Pads 0.290 &#x00D7; 0.280 and 0.280 &#x00D7; 0.290 respectively.
- **land pattern** — KiCad 4/2/4/2 lands 0.375 &#x00D7; 0.35, radial centre 0.7625, pitch 0.50. Compare Bosch p. 95 lands 0.35 &#x00D7; 0.30 on 1.55 centres. Clear central area of tracks and vias.
- **marking** — Bosch p. 96 defines every production character as variable CCC. C189518 photo.jpg supports the index dot and trace row. Show only the fixed pin-one dot.
- **model reference** — Use Bosch p. 92 dimensions. KiCad generic model is 1.025 high with 0.25 square contacts. Draw correct .65 height. Index size, finish and layer split illustrative. Omit underside process detail.
- **orientation** — Pin 1 SDO upper left, pin 4 lower left. Keep axis direction per Bosch sensor orientation. The land drawing on p. 95 is rotated from p. 92.
- **package reference** — BMA456 reference 0 273 141 282, LGA-12 per Bosch p. 1 and p. 92. No packing claim.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456` |
| Type | IC |
| Package / style | lga 12 |
| Outline | 2.0 &#x00D7; 2.0 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C, 3- or 4-wire SPI, secondary I&#x00B2;C master |
| Range | &#x00B1;2, &#x00B1;4, &#x00B1;8 or &#x00B1;16 g |
| Supply voltage | VDD 1.62 to 3.6 V, VDDIO 1.2 to 3.6 V |





## Engineering drawings


[![Bosch Sensortec BMA456 16-bit triaxial accelerometer, LGA-12 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.65 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.0 mm |
| Maximum Height | 0.7 mm |
| Width | 2.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BMA456` |
| JLCPCB | [`C189518`](https://jlcpcb.com/partdetail/C189518) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDO | bidirectional |
| 2 | SDX | bidirectional |
| 3 | VDDIO | power_in |
| 4 | ASDA | bidirectional |
| 5 | INT1 | bidirectional |
| 6 | INT2 | bidirectional |
| 7 | VDD | power_in |
| 8 | GNDIO | power_in |
| 9 | GND | power_in |
| 10 | ~{CSB} | input |
| 11 | ASCL | output |
| 12 | SCX | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Bosch BST-BMA456-DS000-09 revision 3.6 pp. 1&#x2013;2, 88&#x2013;92, 95&#x2013;96 and C189518 front in queue/301_600/evidence/595/. The SparkFun BMA400 datasheet link is incorrect.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer` |
| 5 | `lga_12` |
| 14 | `bosch_sensortec` |
| 15 | `bma456` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456.kicad_mod) |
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
| **Lga-12 2x2mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-12_2x2mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_lga_12_bosch_sensortec_bma456)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lga_12/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).