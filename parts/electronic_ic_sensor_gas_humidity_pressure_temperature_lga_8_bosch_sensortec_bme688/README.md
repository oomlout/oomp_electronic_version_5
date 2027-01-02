# Bosch Sensortec BME688 gas, humidity, pressure and temperature sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gas_humidity_pressure_temperature/lga_8/bosch_sensortec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7V8ZIZ`** or the three words **situate cradle present**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check mirrored footprint versus sensor top view, vent clearance, I2C address and reflow instructions.
- **board evidence** — U1 on sparkfun_qwiic_environmental_sensor_bme688_qwiic_bme688. BME688LGA. Eight 0.40 square pads, 0.80 pitch, 2.40 row centres. Pads 1/7 ground, 6/8 3.3V, CSB 2, SDI/SDA 3, SCK 4, SDO 5.
- **dimensions** — P. 53 LGA8 3 by 3 by 0.93 mm nominal including 0.13 substrate, 2.80 cap and 0.35 vent. Illustrative cap wall, substrate metallization and dark marking per p. 55.
- **land pattern** — P. 54 0.40 square lands at 0.80 pitch on 2.40 row centres. KiCad uses rounded 0.50 &#x00D7; 0.525 lands on 2.375 row centres with matching paste. Check mask and paste or provide Bosch lands before fabrication. Keep vent open and confirm I2C straps.
- **marking** — P. 55 Table 27 fixed mass production T. Omit lot counter CCC, subcontractor L and sample identifiers.
- **model reference** — P. 53 LGA8 3 by 3 by 0.93 mm nominal including 0.13 substrate, 2.80 cap and 0.35 vent. Illustrative cap wall, substrate metallization and dark marking per p. 55.
- **orientation** — Pin 1 clockwise from above. Pin-compatible Sensor:BME680 is a symbol only. Marking view p. 55 has the pin 1 index at lower right.
- **package reference** — LGA 8


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Bosch Sensortec |
| OOMP ID | `electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688` |
| Type | IC |
| Package / style | lga 8 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Humidity range | 0 to 100 % RH, non-condensing |
| Interface supply voltage | 1.2 to 3.6 V |
| Interfaces | I&#x00B2;C or SPI |
| Pressure range | 300 to 1100 hPa |
| Supply voltage | 1.71 to 3.6 V |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Bosch Sensortec BME688 gas, humidity, pressure and temperature sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.93 mm |
| Lead Pitch | 0.8 mm |
| Length | 3 mm |
| Maximum Height | 1 mm |
| Vent Diameter | 0.35 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BME688` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | CSB | input |
| 3 | SDI | bidirectional |
| 4 | SCK | input |
| 5 | SDO | bidirectional |
| 6 | VDDIO | power_in |
| 7 | GND | power_in |
| 8 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/bosch-sensortec/BME688/13681261)



Bosch BST-BME688-DS000-03 revision 1.3 pp. 7, 12&#x2013;13 and 51&#x2013;55. Technical code 0 273 017 016.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `gas_humidity_pressure_temperature` |
| 5 | `lga_8` |
| 14 | `bosch_sensortec` |
| 15 | `bme688` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688.kicad_mod) |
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
| **Bosch lga-8 3x3mm p0.8mm clockwisepinnumbering** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/Bosch_LGA-8_3x3mm_P0.8mm_ClockwisePinNumbering.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688)



[Browse this category](../../navigation/electronic/ic/sensor/gas_humidity_pressure_temperature/lga_8/bosch_sensortec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).