# Sensirion SCD41-D-R2 photoacoustic CO&#x2082; sensor with humidity and temperature, LGA-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gas_carbon_dioxide/lga_20_ep/sensirion/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8TVATH`** or the three words **time frozen install**.






## Drawing and model handoff

- **assembly** — Confirm 3.3 V peak current and ripple, SDA/SCL pull-ups, airflow, thermal clearance and stencil. Reflow once only, peak at most 245 &#x00B0;C for 30 s. Keep membrane dry and in place. Do not wash.
- **board evidence** — Adafruit SCD-41 X1. 1.25 mm pitch 20 terminals and 4.8 mm square P$1 ground matching EP21. VDD7 and VDDH19 share N$3, 6/20 GND, 9 SCL and 10 SDA, remaining pads open. Native symbol omits DNC contacts, custom symbol exposes each pad explicitly.
- **dimensions** — 10.1 &#x00B1;0.3 mm square LGA. Nominal height 6.3 mm from 5.5 &#x00B1;0.3 cap plus 0.8 &#x00B1;0.2 substrate, worst-case stack 6.8. Twenty lands at 1.25 pitch plus four ground sublands over pad 21.
- **land pattern** — KiCad SCD4x 1.90 &#x00D7; 0.85 mm leads at 4.15 mm offset and 4.80 mm centre pad. Rev. 1.7 example 1.50 &#x00D7; 0.80 at 4.00 offset. Review paste openings and keep &#x00D8;0.60 mm around thermal relief free of solder and flux per Fig. 4. At (+2.94,+2.94) nominal radial clearance to rounded paste apertures 10 and 11 is only about 0.012 mm. Check stencil tolerance and flux spread or relieve the apertures.
- **marking** — Fig. 6 shows SCD41 laser marked on cap sidewall. Model includes only that fixed text as separate side geometry. Do not apply top text or synthesize the serial matrix.
- **model reference** — SCD4x Fig. 3 top view with notched white membrane. Nominal envelope. Cap curves, wall chosen for SCD41 legend and colours illustrative.
- **orientation** — Top view p. 5. Membrane notch and substrate dot indicate pin 1, upper left. Pin 7 and pin 19 must share a rail. Route GND to 6, 20 and 21. DNC lands must be soldered and isolated.
- **package reference** — Sensirion SCD4x Version 1.7 April 2025. SCD41 range p. 1, power and pin map pp. 4&#x2013;5, package and land drawing p. 24, reflow and laser marking p. 26, order p. 27.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sensirion |
| OOMP ID | `electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2` |
| Type | IC |
| Package / style | lga 20 ep |
| Outline | 10.1 &#x00D7; 10.1 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Article number | 3.000.961 |
| Co2 range | 400 to 5000 ppm specified accuracy range |
| Interface | I&#x00B2;C, single-shot and periodic modes |
| Peak current | 205 mA maximum at 3.3 V |
| Ripple | 30 mV peak-to-peak maximum unloaded |
| Supply voltage | 2.4 to 5.5 V |





## Engineering drawings


[![Sensirion SCD41-D-R2 photoacoustic CO&#x2082; sensor with humidity and temperature, LGA-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 4.8 mm |
| Exposed Pad Width | 4.8 mm |
| Height | 6.3 mm |
| Lead Pitch | 1.25 mm |
| Length | 10.1 mm |
| Maximum Height | 6.8 mm |
| Width | 10.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SCD41-D-R2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DNC | no_connect |
| 2 | DNC | no_connect |
| 3 | DNC | no_connect |
| 4 | DNC | no_connect |
| 5 | DNC | no_connect |
| 6 | GND | power_in |
| 7 | VDD | power_in |
| 8 | DNC | no_connect |
| 9 | SCL | input |
| 10 | SDA | bidirectional |
| 11 | DNC | no_connect |
| 12 | DNC | no_connect |
| 13 | DNC | no_connect |
| 14 | DNC | no_connect |
| 15 | DNC | no_connect |
| 16 | DNC | no_connect |
| 17 | DNC | no_connect |
| 18 | DNC | no_connect |
| 19 | VDDH | power_in |
| 20 | GND | power_in |
| 21 | EP_GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://sensirion.com/products/catalog/SCD41)



Sensirion SCD4x Version 1.7 April 2025. SCD41 range p. 1, power and pin map pp. 4&#x2013;5, package and land drawing p. 24, reflow and laser marking p. 26, order p. 27.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `gas_carbon_dioxide` |
| 5 | `lga_20_ep` |
| 14 | `sensirion` |
| 15 | `scd41_d_r2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2)



[Browse this category](../../navigation/electronic/ic/sensor/gas_carbon_dioxide/lga_20_ep/sensirion/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).