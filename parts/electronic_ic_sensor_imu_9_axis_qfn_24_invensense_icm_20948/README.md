# InvenSense ICM-20948 nine-axis inertial sensor, 3 mm QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/imu_9_axis/qfn_24/invensense/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8CG3OD`** or the three words **sting category blue**.






## Drawing and model handoff

- **assembly** — Hold MicroMod Asset Tracker U13 and Watershed U6 for open FSYNC. Ground pin 11 if unused per table 10. Verify level shifting, REGOUT and supply 0.1 &#x00B5;F capacitors, startup nCS/SCLK, exposed pad clearance and changed stencil before release.
- **board evidence** — Four IC-14247 sites match pinout, 1.8 V VDD and VDDIO, grounded 18/20 and unused 19. Original corner lands 0.495 mm long at 1.5525 radial offset, others 0.60 at 1.50, all 0.25 wide. Auto pHAT U7 and Qwiic U2 route FSYNC to level translators.
- **dimensions** — Table 24. 3.00 &#x00B1;0.10 mm square, 1.00 &#x00B1;0.05 high. Six 0.20 &#x00D7; 0.30 nominal terminals per side at 0.40 pitch. Exposed metal 1.70 &#x00D7; 1.54 mm.
- **land pattern** — Official KiCad InvenSense footprint with centre keepout and 24 lands 0.55 &#x00D7; 0.20 at 0.40 pitch. Do not solder the exposed pad per section 4.4. Leave pins 1&#x2013;6, 14&#x2013;17 and 19 open. Ground 18 and reserved pin 20.
- **marking** — Table 25, Fig. 15 and LCSC photo agree on I2948 with upper-left index. Preserve only the first line. Omit lot and YYWW.
- **model reference** — Reuse the MPU-9250 display geometry after comparison with Fig. 14 and Table 24. Exposed metal visible on underside. Edge radii and laser colour illustrative.
- **orientation** — Top view pin 1 upper left. Number down left edge, then counterclockwise. Original EAGLE orientations R180 on Asset Tracker, Auto pHAT and Qwiic 9DoF, R0 on Watershed. Confirm sensor axes in firmware.
- **package reference** — ICM-20948 with no order suffix. The dagger in the ordering table denotes compliance. QFN-24 with exposed die pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | InvenSense |
| OOMP ID | `electronic_ic_sensor_imu_9_axis_qfn_24_invensense_icm_20948` |
| Type | IC |
| Package / style | qfn 24 |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Accelerometer ranges | &#x00B1;2, &#x00B1;4, &#x00B1;8, &#x00B1;16 g |
| Compass range | &#x00B1;4900 &#x00B5;T |
| Gyroscope ranges | &#x00B1;250, &#x00B1;500, &#x00B1;1000, &#x00B1;2000 &#x00B0;/s |
| Interface | SPI to 7 MHz or I&#x00B2;C to 400 kHz |
| Io supply voltage | 1.71&#x2013;1.95 V |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C, compass &#x2212;30 to +85 &#x00B0;C |
| Supply voltage | 1.71&#x2013;3.6 V |





## Engineering drawings


[![InvenSense ICM-20948 nine-axis inertial sensor, 3 mm QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.7 mm |
| Exposed Pad Width | 1.54 mm |
| Height | 1.0 mm |
| Length | 3.0 mm |
| Pitch | 0.4 mm |
| Terminal Length | 0.3 mm |
| Terminal Width | 0.2 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ICM-20948` |
| JLCPCB | [`C726001`](https://jlcpcb.com/partdetail/C726001) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | NC | no_connect |
| 2 | NC | no_connect |
| 3 | NC | no_connect |
| 4 | NC | no_connect |
| 5 | NC | no_connect |
| 6 | NC | no_connect |
| 7 | AUX_CL | output |
| 8 | VDDIO | power_in |
| 9 | SDO/AD0 | bidirectional |
| 10 | REGOUT | passive |
| 11 | FSYNC | input |
| 12 | INT1 | output |
| 13 | VDD | power_in |
| 14 | NC | no_connect |
| 15 | NC | no_connect |
| 16 | NC | no_connect |
| 17 | NC | no_connect |
| 18 | GND | power_in |
| 19 | RESV | no_connect |
| 20 | GND | passive |
| 21 | AUX_DA | bidirectional |
| 22 | ~{CS} | input |
| 23 | SCL/SCLK | input |
| 24 | SDA/SDI | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TDK InvenSense DS-000189 rev 1.5. Ordering p. 1, pins and exposed pad pp. 19&#x2013;20, dimensions pp. 84&#x2013;85, marking p. 86. LCSC C726001 top and underside photographs.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_imu_9_axis_qfn_24_invensense_icm_20948)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `imu_9_axis` |
| 5 | `qfn_24` |
| 14 | `invensense` |
| 15 | `icm_20948` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_imu_9_axis_qfn_24_invensense_icm_20948.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_imu_9_axis_qfn_24_invensense_icm_20948.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_imu_9_axis_qfn_24_invensense_icm_20948)



[Browse this category](../../navigation/electronic/ic/sensor/imu_9_axis/qfn_24/invensense/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).