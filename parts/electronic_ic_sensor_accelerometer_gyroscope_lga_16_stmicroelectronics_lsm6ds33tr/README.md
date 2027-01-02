# STMicroelectronics LSM6DS33TR six-axis motion sensor

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer_gyroscope/lga_16/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`36TKYW`** or the three words **faculty velvet often**.






## Drawing and model handoff

- **dimensions** — Body 3 &#x00D7; 3 mm. Height up to 0.86 mm. Pitch 0.5 mm.
- **land pattern** — Check 3 &#x00D7; 5 opposing land arrangement and sensor axes.
- **model reference** — Package_LGA:LGA-16_3x3mm_P0.5mm_LayoutBorder3x5y
- **open questions** — No verified symbol selected.
- **orientation** — VDDIO at 1. Tie 8 through 11 and 15 to ground. Leave 14 electrically open but soldered.
- **package reference** — LGA-16L.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_accelerometer_gyroscope_lga_16_stmicroelectronics_lsm6ds33tr` |
| Type | IC |
| Package / style | lga 16 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Accelerometer range | &#x00B1;2, &#x00B1;4, &#x00B1;8 or &#x00B1;16 g |
| Interface | I&#x00B2;C or SPI |
| Supply voltage | 1.71 to 3.6 V |





## Engineering drawings


[![STMicroelectronics LSM6DS33TR six-axis motion sensor A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 3 mm |
| Maximum Height | 0.86 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LSM6DS33TR` |
| JLCPCB | [`C95231`](https://jlcpcb.com/partdetail/C95231) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDDIO | power_in |
| 2 | SCL | input |
| 3 | SDA | bidirectional |
| 4 | SDO/SA0 | bidirectional |
| 5 | CS | input |
| 6 | INT2 | output |
| 7 | INT1 | output |
| 8 | RES_GND | passive |
| 9 | RES_GND | passive |
| 10 | RES_GND | passive |
| 11 | RES_GND | passive |
| 12 | GND | power_in |
| 13 | GND | power_in |
| 14 | NC | no_connect |
| 15 | RES_GND | passive |
| 16 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST DocID027423 Rev. 5 p. 1 TR selection, pp. 13&#x2013;14 pins and p. 72 outline.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_gyroscope_lga_16_stmicroelectronics_lsm6ds33tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer_gyroscope` |
| 5 | `lga_16` |
| 14 | `stmicroelectronics` |
| 15 | `lsm6ds33tr` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_gyroscope_lga_16_stmicroelectronics_lsm6ds33tr.kicad_mod) |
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
| **Lga-16 3x3mm p0.5mm layoutborder3x5y** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-16_3x3mm_P0.5mm_LayoutBorder3x5y.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_gyroscope_lga_16_stmicroelectronics_lsm6ds33tr)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer_gyroscope/lga_16/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).