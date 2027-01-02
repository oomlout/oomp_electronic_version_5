# Infineon XENSIV PASCO2V01BUMA1 photoacoustic CO2 sensor, 12 V, LG-MLGA-14-1

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/gas_carbon_dioxide/lg_mlga_14_1/infineon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`48KLPM`** or the three words **hold venue era**.






## Drawing and model handoff

- **assembly** — AN213134 &#x00A7;3.4 solder all 14 pads. 11 and 13 must ground. 12 and 14 mechanically required, electrically open or ground. MSL3, peak 245 &#x00B0;C. Keep diffusion port open. Review vent, light, vibration, heat, 12 V filtering and jumper state.
- **board evidence** — SparkFun Qwiic XENSIV U1 IC-19132 exact order. 3.3 V on 1, 12 V on 10. 2 RX, 3 SCL, 4 SDA/TX, 7 INT, 9 PWM. 5 and 8 use PWM and PSEL jumpers. 6 and 11&#x2013;14 grounded as allowed. Check strap population.
- **dimensions** — Figure 12 nominal 14 &#x00D7; 13.8 &#x00D7; 7.48 mm. Body height &#x00B1;0.2 mm. Carrier 1.14 &#x00B1;0.15. Package contact pitch 2.53 &#x00B1;0.1 versus PCB pattern 2.54.
- **land pattern** — LG-MLGA-14-1 footprint PDF. All 14 lands and 26 apertures per drawing. 0.05 nominal mask expansion from SparkFun, small rounding differences on inner mask rectangles. Review clearances and tent vias. Leave small unnumbered module pads open.
- **marking** — AN213134 p. 3 Fig. 1 supports XENSIV&#x2122; PAS CO2 along PCB edge. Modelled directly as geometry. Omit logo, matrix and other chamber codes. No overlay on gas cell.
- **model reference** — Infineon p. 34 Fig. 12 and AN213134 p. 3 Fig. 1. Photo-based gold cell, white port, board, controller and driver. Lettering, component heights, leads and finishes illustrative. No matched installed KiCad model.
- **orientation** — Top view pin 1 lower left, 10 upper left, gold gas cell left, diffuser near 1. Mirror package bottom view for PCB. Rotate AN213134 fig. 7 before comparison.
- **package reference** — LG-MLGA-14-1 only. See https://www.infineon.com/package/LG-MLGA-14-1 . Exclude V15 and daughterboards.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Infineon Technologies |
| OOMP ID | `electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1` |
| Type | IC |
| Package / style | lg mlga 14 1 |
| Outline | 14.0 &#x00D7; 13.8 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Co2 | 0&#x2013;32000 ppm functional, &#x00B1;(30 ppm + 3% of reading) at 400&#x2013;5000 ppm under specified conditions |
| Humidity | 0&#x2013;85% RH noncondensing |
| Interface | I2C, UART or PWM |
| Supply | Logic 3.0&#x2013;3.6 V and IR emitter 10.8&#x2013;13.2 V |
| Temperature | 0 to +50 &#x00B0;C |





## Engineering drawings


[![Infineon XENSIV PASCO2V01BUMA1 photoacoustic CO2 sensor, 12 V, LG-MLGA-14-1 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Thickness | 1.14 mm |
| Height | 7.48 mm |
| Land Pitch | 2.54 mm |
| Length | 14.0 mm |
| Width | 13.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PASCO2V01BUMA1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD3V3 | power_in |
| 2 | RX | bidirectional |
| 3 | SCL | bidirectional |
| 4 | TX/SDA | bidirectional |
| 5 | PWM_DIS | input |
| 6 | GND | power_in |
| 7 | INT | output |
| 8 | PSEL | input |
| 9 | PWM | output |
| 10 | VDD12 | power_in |
| 11 | GND | power_in |
| 12 | MP12 | passive |
| 13 | GND | power_in |
| 14 | MP14 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.infineon.com/part/PASCO2V01)



Infineon PASCO2V01 V1.8 2025-09-26 pp. 5, 7, 34. AN213134 rev 1.30 pp. 3, 7&#x2013;8 and LG-MLGA-14-1 footprint drawing saved under queue/301_600/evidence/415. Discontinued. Exact order cross-check https://www.digikey.com/en/products/detail/infineon-technologies/PASCO2V01BUMA1/16570758





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `gas_carbon_dioxide` |
| 5 | `lg_mlga_14_1` |
| 14 | `infineon` |
| 15 | `pasco2v01buma1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1)



[Browse this category](../../navigation/electronic/ic/sensor/gas_carbon_dioxide/lg_mlga_14_1/infineon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).