# Analog Devices ADXL313WACPZ-RL7 automotive 3-axis accelerometer, LFCSP-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lfcsp_32_ep/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`BHMQEL`** or the three words **amused hybrid neither**.






## Drawing and model handoff

- **assembly** — Ground and solder EP. Leave 7 and NCs open. 2 open or VS, 22 open or GND. Review accelerometer mounting stress, axis directions, VDDIO and SPI/I2C strapping.
- **board evidence** — SparkFun SEN-17241 U1 IC-15318. 1/3/4/EP GND, VS and VDD_IO share N$3. 6 CS, 20/21 interrupts, 23/24/26 bus. Reserved positions open. Source 32 RESERVED correctly open under Rev D NC rule. EPAD maps to 33. Reel unspecified.
- **dimensions** — Fig. 30 body 5.00 &#x00B1;0.10 square, EP 3.60 &#x00B1;0.10, height nominal 1.45 &#x00B1;0.10. Ordering table lists 1.55 maximum.
- **land pattern** — Fig. 31 and SparkFun copper 0.57 x 0.30 at &#x00B1;2.385, EP 3.60. KiCad 0.875 x 0.25 at &#x00B1;2.4375 and 3.60 EP. Same numbering and pitch, review stencil before changing pattern.
- **marking** — https://www.sparkfun.com/media/catalog/product/1/7/17241-SparkFun_3-Axis_Digital_Accelerometer_Breakout_-_ADXL313__Qwiic_03.jpg . Use clear 313 line only. Omit prefix, logo and production codes. Fig. 30 shows index.
- **model reference** — Fig. 30 geometry. Omit small EP relief and approximate index. Stock KiCad STEP is only 0.81 high.
- **orientation** — SparkFun SEN-17241 image 03 rotated clockwise places the dot at top left. Read 313 horizontally.
- **package reference** — CP-32-17 thick quad. RL is a separate 4000-piece reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7` |
| Type | IC |
| Package / style | lfcsp 32 ep |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | SPI or I2C |
| Range | &#x00B1;0.5, &#x00B1;1, &#x00B1;2 or &#x00B1;4 g |
| Supply | 2.0&#x2013;3.6 V |
| Temperature | -40 to +105 C |





## Engineering drawings


[![Analog Devices ADXL313WACPZ-RL7 automotive 3-axis accelerometer, LFCSP-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.6 mm |
| Height | 1.45 mm |
| Lead Pitch | 0.5 mm |
| Length | 5.0 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADXL313WACPZ-RL7` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RESERVED | passive |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | VS | power_in |
| 6 | ~{CS} | input |
| 7 | RESERVED | no_connect |
| 8 | NC | no_connect |
| 9 | NC | no_connect |
| 10 | NC | no_connect |
| 11 | NC | no_connect |
| 12 | NC | no_connect |
| 13 | NC | no_connect |
| 14 | NC | no_connect |
| 15 | NC | no_connect |
| 16 | NC | no_connect |
| 17 | NC | no_connect |
| 18 | NC | no_connect |
| 19 | NC | no_connect |
| 20 | INT1 | output |
| 21 | INT2 | output |
| 22 | RESERVED | passive |
| 23 | SDO/ALT_ADDRESS | bidirectional |
| 24 | SDA/SDI/SDIO | bidirectional |
| 25 | NC | no_connect |
| 26 | SCL/SCLK | input |
| 27 | NC | no_connect |
| 28 | NC | no_connect |
| 29 | NC | no_connect |
| 30 | NC | no_connect |
| 31 | VDD_IO | power_in |
| 32 | NC | no_connect |
| 33 | EP_GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/adxl313.html)



Analog Devices ADXL313 Rev. D pp. 1, 6 and 29. CP-32-17, selected 1000-piece RL7 reel.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer` |
| 5 | `lfcsp_32_ep` |
| 14 | `analog_devices` |
| 15 | `adxl313wacpz_rl7` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7.kicad_mod) |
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
| **Lfcsp-32-1ep 5x5mm p0.5mm ep3.6x3.6mm** | — | [STEP](data/kicad_models/Package_CSP.3dshapes/LFCSP-32-1EP_5x5mm_P0.5mm_EP3.6x3.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_lfcsp_32_ep_analog_devices_adxl313wacpz_rl7)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lfcsp_32_ep/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).