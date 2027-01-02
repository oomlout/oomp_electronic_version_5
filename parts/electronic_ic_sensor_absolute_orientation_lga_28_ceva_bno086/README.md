# CEVA BNO086 nine-axis absolute orientation sensor hub, LGA-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/absolute_orientation/lga_28/ceva/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6UNX0S`** or the three words **question start add**.






## Drawing and model handoff

- **assembly** — MSL 1. Confirm Bosch BMF055 mechanical and assembly guidance before fabrication. Check 32.768 kHz crystal load, CAP bypass, interrupt and interface straps. Verify BNO086 by firmware or order.
- **board evidence** — SEN-22857 U2 IC-19164 labelled BNO086. 2,10,25 grounded, 3 and 28 at 3.3 V. CAP9 C1, Y1 on 26/27, ENV_SCL/SDA 15/16 with R10/R9, host 17-20. Reserved pads open. Source 26 label omits XOUT32 function.
- **dimensions** — Figure 7-1 body 5.2 x 3.8 mm, height 1.18 maximum. KiCad 1.025 display height.
- **land pattern** — P. 54 0.25 x 0.675 long-edge, 0.25 x 0.575 short-edge. KiCad 0.254 x 0.675. SparkFun 0.25 x 1.0 centred at 1.7 and 2.4. All 0.50 pitch. Review heel overlap and stencil.
- **marking** — 701 upper right per figure 7-3 and SparkFun photo. Omit internal-use and counter rows. Shared package code cannot establish firmware.
- **model reference** — KiCad LGA-28 geometry reviewed for BNO080 reused for common outline, dot and type size indicative.
- **orientation** — Pin 1 top left after rotating SparkFun photograph and figure 7-2 counterclockwise 90 degrees.
- **package reference** — Bosch physical LGA-28 with CEVA firmware. BNO080 and BNO055 are distinct products.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | CEVA |
| OOMP ID | `electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno086` |
| Type | IC |
| Package / style | lga 28 |
| Outline | 5.2 &#x00D7; 3.8 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Capacitor | 100 nF CAP to ground |
| Interface | I2C, SPI or UART |
| Interface voltage | VDDIO 1.65 to 3.6 V |
| Supply voltage | VDD 2.4 to 3.6 V |





## Engineering drawings


[![CEVA BNO086 nine-axis absolute orientation sensor hub, LGA-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.025 mm |
| Lead Pitch | 0.5 mm |
| Length | 5.2 mm |
| Maximum Height | 1.18 mm |
| Width | 3.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BNO086` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | RESV_NC | no_connect |
| 2 | GND | power_in |
| 3 | VDD | power_in |
| 4 | BOOTN | input |
| 5 | PS1 | input |
| 6 | PS0/WAKE | input |
| 7 | RESV_NC | no_connect |
| 8 | RESV_NC | no_connect |
| 9 | CAP | passive |
| 10 | CLKSEL0 | input |
| 11 | NRST | input |
| 12 | RESV_NC | no_connect |
| 13 | RESV_NC | no_connect |
| 14 | H_INTN | output |
| 15 | ENV_SCL | bidirectional |
| 16 | ENV_SDA | bidirectional |
| 17 | SA0/H_MOSI | input |
| 18 | H_CSN | input |
| 19 | H_SCL/SCK/RX | bidirectional |
| 20 | H_SDA/H_MISO/TX | bidirectional |
| 21 | RESV_NC | no_connect |
| 22 | RESV_NC | no_connect |
| 23 | RESV_NC | no_connect |
| 24 | RESV_NC | no_connect |
| 25 | GND | power_in |
| 26 | XOUT32/CLKSEL1 | output |
| 27 | XIN32 | input |
| 28 | VDDIO | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-vr-imu-breakout-bno086-qwiic.html)



CEVA BNO08X 1000-3927 v1.17 BNO085/BNO086 pp. 1, 10, 53-55. SparkFun SEN-22857 package photo queue/301_600/evidence/478/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno086)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `absolute_orientation` |
| 5 | `lga_28` |
| 14 | `ceva` |
| 15 | `bno086` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno086.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno086.kicad_mod) |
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
| **Lga-28 5.2x3.8mm p0.5mm** | — | [STEP](data/kicad_models/Package_LGA.3dshapes/LGA-28_5.2x3.8mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno086)



[Browse this category](../../navigation/electronic/ic/sensor/absolute_orientation/lga_28/ceva/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).