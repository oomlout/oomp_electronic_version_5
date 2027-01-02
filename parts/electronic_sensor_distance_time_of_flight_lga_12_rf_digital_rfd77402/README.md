# RF Digital Simblee RFD77402 time-of-flight sensor module, 12 pads

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/distance/time_of_flight/lga_12/rf_digital/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1A3P0Y`** or the three words **camp museum between**.






## Drawing and model handoff

- **assembly** — Hold assembly. Original pads are 0.55 by 1.00 on 2.60 mm rows versus recommended 0.55 by 0.60 on 2.00 rows. Verify paste, solder mask and orientation. Rail 3.3 V is already at maximum, check tolerance, laser safety and optical keepout.
- **board evidence** — U1 on sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor. RFD77402 on custom 12-pad footprint, 0.75 pitch and 2.6 row spacing. INT 1, SCL 5, SDA 6, 3.3 V 8/10, ground 9/12 and others open. Schematic unavailable.
- **dimensions** — P. 33 Figs. 18&#x2013;19 body 4.80 by 2.80 by 1.00. RX at -1.66, TX at 1.70, both &#x00D8;0.90. Lens relief, substrate colour, terminal thickness and optics illustrative.
- **land pattern** — P. 33 Fig. 19 copper coordinates. Width 0.55 by 0.60 on 0.75 pitch. Overall span 2.60 implies 2.00 row centres. Pin 1 lower left chamfer 0.197. Set board mask expansion 0.05 per side for 0.65 by 0.70 openings and verify chamfer clearance.
- **marking** — P. 33 pin 1 dot only. No literal package legend established.
- **model reference** — P. 33 Figs. 18&#x2013;19 body 4.80 by 2.80 by 1.00. RX at -1.66, TX at 1.70, both &#x00D8;0.90. Lens relief, substrate colour, terminal thickness and optics illustrative.
- **orientation** — P. 33 Fig. 18 top with TX to right, RX to left. Pin 1 at upper right by TX, 6 at upper left. Rotate 90&#x00B0; counterclockwise for the p. 6 pin map and source board.
- **package reference** — LGA 12


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | RF Digital |
| OOMP ID | `electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402` |
| Type | Sensor |
| Package / style | distance |
| Outline | 4.8 &#x00D7; 2.8 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I2C 7-bit address 0x4C, up to 1 MHz. Configure open-drain INT for a 1.8 V pull-up. |
| Measurement | 100&#x2013;2000 mm with 90% target reflectivity, dark environment and no cover glass. Up to 10 Hz. |
| Operating temperature | -10 to +60 &#x00B0;C |
| Optical | 850 nm VCSEL, 55&#x00B0; field of view, 29&#x00B0; illumination. See pp. 34&#x2013;35 for cover glass and safety. |
| Supply voltage | 2.7&#x2013;3.3 V, 3.0 V typical |





## Engineering drawings


[![RF Digital Simblee RFD77402 time-of-flight sensor module, 12 pads A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Lead Pitch | 0.75 mm |
| Length | 4.8 mm |
| Lens Diameter | 0.9 mm |
| Lens Spacing | 3.36 mm |
| Pad Length | 0.6 mm |
| Pad Width | 0.55 mm |
| Row Spacing | 2.0 mm |
| Width | 2.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RFD77402` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | INT | output |
| 2 | NC | no_connect |
| 3 | NC | no_connect |
| 4 | NC | no_connect |
| 5 | SCL | input |
| 6 | SDA | bidirectional |
| 7 | NC | no_connect |
| 8 | VDD | power_in |
| 9 | GND | power_in |
| 10 | VDD | power_in |
| 11 | NC | no_connect |
| 12 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/qwiic-distance-sensor-rfd77402-hookup-guide/resources-and-going-f)



RF Digital RFD77402 datasheet v1.8, 24 July 2017, pp. 5&#x2013;8, 33&#x2013;35.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `distance` |
| 4 | `time_of_flight` |
| 5 | `lga_12` |
| 14 | `rf_digital` |
| 15 | `rfd77402` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402)



[Browse this category](../../navigation/electronic/sensor/distance/time_of_flight/lga_12/rf_digital/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).