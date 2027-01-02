# Sensirion SCD30 NDIR CO&#x2082;, humidity and temperature sensor module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/sensor/gas_carbon_dioxide/sensirion/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7FVMXE`** or the three words **salt point easily**.






## Drawing and model handoff

- **assembly** — Hold for physical orientation, header fit, air paths on both sides and sensor opening clearance. Verify 3.3 V minimum under load. Sensor-side R3 sections 2 and 4 pull up to 3.3 V through 10 k&#x03A9;. With the internal 45 k&#x03A9; to 3 V the ideal idle voltage is 3.245 V, above the 3.0 V I&#x00B2;C input maximum on pp. 3 and 5. Q2 does not isolate X1 from R3. Use compliant pull-ups or confirm the fitted revision explicitly tolerates this voltage before power-up. Leave SEL open or low for I&#x00B2;C.
- **board evidence** — Adafruit SCD30 X1. 3.3V, GND, SCL_3V, SDA_3V, RDY, PWM open, SEL open agree with I&#x00B2;C. Source holes at x 10.03, y 16.38 down to 1.14 on 2.54 pitch. Position relative to body appears mirrored from Fig. 2. Do not assume same mounting side.
- **dimensions** — Module 35 &#x00D7; 23 mm &#x00B1;0.2, thickness envelope 7 &#x00B1;0.7 mm. Board 1.60 &#x00B1;0.20 mm. Seven &#x00D8;1 &#x00B1;0.15 mm holes span 15.24 &#x00B1;0.30 mm.
- **land pattern** — Host footprint follows p. 4 nominal holes, pitch and offsets with Adafruit &#x00D8;1.778 mm host copper and &#x00D8;1.0 drills. Select actual joining pins and standoff independently. This pattern assumes the module top faces the viewer.
- **marking** — Photo on p. 1 has fine text without a verified invariant marking string. Omit text, do not invent a serial.
- **model reference** — Drawing-based sensor module, top view per Fig. 2. Black optical housing and aperture placement approximated from pp. 1 and 4. No connector attached.
- **orientation** — Pin map p. 5 top view. VDD at upper left, pins increase rightward. Row centres 1.40 mm from top and pin 1 is 1.40 mm from left edge.
- **package reference** — Sensirion SCD30 Version 1.0 D1 May 2020. Photo and specifications pp. 1&#x2013;3, outline p. 4, pinout and order p. 5.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sensirion |
| OOMP ID | `electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30` |
| Type | Module |
| Package / style | sensor |
| Outline | 35 &#x00D7; 23 mm |
| Documented pins | 7 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Article number | 1-101625-10 |
| Co2 range | Accuracy &#x00B1;(30 ppm + 3% of reading) over 400 to 10000 ppm |
| Interface | I&#x00B2;C or Modbus UART, PWM output |
| Peak current | 75 mA |
| Supply voltage | 3.3 to 5.5 V |





## Engineering drawings


[![Sensirion SCD30 NDIR CO&#x2082;, humidity and temperature sensor module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 7 mm |
| Hole Diameter | 1 mm |
| Lead Pitch | 2.54 mm |
| Length | 35 mm |
| Maximum Height | 7.7 mm |
| Pcb Thickness | 1.6 mm |
| Width | 23 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SCD30` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | GND | power_in |
| 3 | TX/SCL | bidirectional |
| 4 | RX/SDA | bidirectional |
| 5 | RDY | output |
| 6 | PWM | output |
| 7 | SEL | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://sensirion.com/products/catalog/SCD30)



Sensirion SCD30 Version 1.0 D1 May 2020. Photo and specifications pp. 1&#x2013;3, outline p. 4, pinout and order p. 5.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `sensor` |
| 4 | `gas_carbon_dioxide` |
| 14 | `sensirion` |
| 15 | `scd30` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30)



[Browse this category](../../navigation/electronic/module/sensor/gas_carbon_dioxide/sensirion/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).