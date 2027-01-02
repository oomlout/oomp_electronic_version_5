# Sensirion SHT31-DIS-B2.5KS digital relative humidity and temperature sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_8/sensirion/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1Q714S`** or the three words **clump decide clog**.






## Drawing and model handoff

- **assembly** — Ground R and solder the die pad to VSS. Keep port clean and place 100 nF close to VDD per &#x00A7;3.1. SDA and SCL require pull-ups. KiCad labels SCL input but the sensor supports clock stretching. Leave unused ALERT open.
- **board evidence** — Adafruit SHT31 Breakout U1. R1/R2 pull SCL/SDA high, R3 pulls ADDR low for 0x44 and R4 pulls nRESET high, all 10 k&#x03A9;. ALERT goes to JP2. R, VSS and THERMAL (KiCad 9) grounded. C1 is 10 &#x00B5;F.
- **dimensions** — Fig. 14. Body 2.5 &#x00B1;0.1 square, height 0.9 &#x00B1;0.1. Pitch 0.5, die pad 1.1 &#x00D7; 1.8 with 0.3 &#x00D7; 45&#x00B0; cut. Cavity envelope 1.5 maximum including displacement.
- **land pattern** — KiCad copper matches Fig. 15 with 0.55 &#x00D7; 0.25 lands on 2.35 row centres and chamfered 1.0 &#x00D7; 1.7 centre. Check I/O paste offset of 0.1 outward per side, absent from stock footprint. Host lands 0.60 &#x00D7; 0.25 on 2.30 centres.
- **marking** — Fig. 13 and &#x00A7;5.1. SHT31 on the top line and DI at the start of the bottom line. Omit variable year and three tracking characters.
- **model reference** — Shared SHT3x-DIS open-cavity package from Fig. 14. Port size and depth, silicon, finish and laser contrast illustrative.
- **orientation** — Top view with pin 1 SDA and laser dot at upper left. Die pad chamfer points to pin 1. EAGLE U1 unrotated.
- **package reference** — Open-cavity DFN-8. Table 23 order 1-101386-01, 2500 per reel. U1 names SHT31-DIS only. Reel size selected for catalogue.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sensirion |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks` |
| Type | IC |
| Package / style | dfn 8 |
| Outline | 2.5 &#x00D7; 2.5 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Humidity | 0 to 100 %RH, &#x00B1;2 %RH typical per Fig. 3 |
| Interface | I&#x00B2;C up to 1 MHz, 0x44 or 0x45 |
| Supply voltage | 2.15 to 5.5 V |
| Temperature | &#x2212;40 to +125 &#x00B0;C, &#x00B1;0.2 &#x00B0;C typical from 0 to 90 &#x00B0;C |





## Engineering drawings


[![Sensirion SHT31-DIS-B2.5KS digital relative humidity and temperature sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.8 mm |
| Exposed Pad Width | 1.1 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.5 mm |
| Length | 2.5 mm |
| Maximum Height | 1.0 mm |
| Width | 2.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SHT31-DIS-B2.5KS` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SDA | bidirectional |
| 2 | ADDR | input |
| 3 | ALERT | output |
| 4 | SCL | input |
| 5 | VDD | power_in |
| 6 | nRESET | input |
| 7 | R | passive |
| 8 | VSS | power_in |
| 9 | VSS | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8586192474855919616-C77361.pdf#page=19)



Sensirion SHT3x-DIS v6, February 2019 pp. 1&#x2013;3, 6, 8&#x2013;9 and 16&#x2013;19. Family PDF reused from rank 162.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `dfn_8` |
| 14 | `sensirion` |
| 15 | `sht31_dis_b2_5ks` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/dfn_8/sensirion/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).