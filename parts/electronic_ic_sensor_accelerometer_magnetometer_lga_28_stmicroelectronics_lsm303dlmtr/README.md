# STMicroelectronics LSM303DLMTR 3-axis accelerometer and 3-axis magnetometer LGA-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer_magnetometer/lga_28/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`167KXY`** or the three words **bulk grow hub**.






## Drawing and model handoff

- **assembly** — Verify actual revision, firmware magnetic register order and gain. No blanket DLH alias. Check simultaneous supplies, capacitor ESR and magnetic clearance.
- **board evidence** — SparkFun SEN-10888 U1. Pins 5/21 tied to 1.8 V for DLH are internally disconnected on DLM. 1/2/3/17/28 ground, 6/7 3V3, 22/23 1V8, 12&#x2013;16 C3 220 nF, 15 C4 4.7 &#x00B5;F. 4 SA0, 18 DRDY, 19/25 SDA and 20/24 SCL, 26/27 interrupts, remaining reserved pins open.
- **dimensions** — 5 &#x00B1;0.15 square, 1 maximum height. 0.30 &#x00D7; 0.40 contacts inset 0.10 at 0.55 pitch.
- **land pattern** — SparkFun host copper 0.70 &#x00D7; 0.40 lands at &#x00B1;2.30 and 0.55 pitch. All 28 centres agree with board. Confirm mask web and paste before manufacture.
- **marking** — Only pin 1 index supported by p. 36. No verified fixed lettering from retired board photo. Omit print pending evidence.
- **model reference** — Illustrative black moulded cap above substrate with index. Colour and edge radii provisional. Maximum height.
- **orientation** — Top view pin 1 upper left, count down left edge. Mirror ST bottom drawing once.
- **package reference** — ST 8192208_B tape and reel. Exclude 14-land DLHC. DLM is specifically identified by SparkFun despite the earlier DLH name in CAD.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr` |
| Type | IC |
| Package / style | lga 28 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I2C 0x1E and 0x18 or 0x19 |
| Sensing | &#x00B1;2/4/8 g and &#x00B1;1.3 to &#x00B1;8.1 gauss |
| Supply | 2.16&#x2013;3.6 V, VDD_IO 1.71 V to VDD+0.1 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![STMicroelectronics LSM303DLMTR 3-axis accelerometer and 3-axis magnetometer LGA-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Lead Pitch | 0.55 mm |
| Length | 5.0 mm |
| Maximum Height | 1.0 mm |
| Terminal Length | 0.4 mm |
| Terminal Width | 0.3 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LSM303DLMTR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RES_GND | passive |
| 2 | GND | power_in |
| 3 | RES_GND | passive |
| 4 | SA0_A | input |
| 5 | NC | no_connect |
| 6 | VDD | power_in |
| 7 | RES_VDD | passive |
| 8 | RES | no_connect |
| 9 | RES | no_connect |
| 10 | RES | no_connect |
| 11 | RES | no_connect |
| 12 | SET2 | passive |
| 13 | RES | no_connect |
| 14 | RES | no_connect |
| 15 | C1 | passive |
| 16 | SET1 | passive |
| 17 | RES_GND | passive |
| 18 | DRDY_M | output |
| 19 | SDA_M | bidirectional |
| 20 | SCL_M | input |
| 21 | NC | no_connect |
| 22 | VDD_IO | power_in |
| 23 | RES_VDD_IO | passive |
| 24 | SCL_A | input |
| 25 | SDA_A | bidirectional |
| 26 | INT1 | output |
| 27 | INT2 | output |
| 28 | RES_GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://github.com/sparkfun/LSM303_Breakout)



ST Doc ID 018725 Rev 1 preliminary pp. 1, 7&#x2013;10, 15 and 36. SparkFun SEN-10888 README product.jpg, DLH legacy.pdf and ST comparison.pdf pp. 4, 7&#x2013;12 in queue/301_600/evidence/517/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer_magnetometer` |
| 5 | `lga_28` |
| 14 | `stmicroelectronics` |
| 15 | `lsm303dlmtr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_magnetometer_lga_28_stmicroelectronics_lsm303dlmtr)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer_magnetometer/lga_28/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).