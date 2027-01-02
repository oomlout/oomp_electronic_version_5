# Analog Devices MAX31865ATP+ platinum RTD to digital converter TQFN-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/rtd_converter/tqfn_20/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9WX5JC`** or the three words **wrap shop similar**.






## Drawing and model handoff

- **assembly** — Ground EP21 to GND1. Tie FORCE2 to FORCE+ for three wires or ground otherwise. Check jumper, R1 and stencil before assembly.
- **board evidence** — Adafruit U1. R1 430 or 4300 ohm 0.1% bridges 1/2 to 3/4. FORCE2 via SJ1. Pin 17 open. DVDD bypass C1 and VDD via FB1 bypass C2. 10, 15, 16 and PAD grounded.
- **dimensions** — 5 square, height 0.75 &#x00B1;0.05, EP 3.25 &#x00B1;0.1 and code-specific L 0.40 &#x00B1;0.10, pitch 0.65.
- **land pattern** — Maxim 90-0010 C 0.95 &#x00D7; 0.35 on 4.68 centres, 3.25 square EP. Matches Adafruit copper despite QFN20_4MM_0.65MM name. Stock KiCad 0.825 &#x00D7; 0.30 on 4.875 centres differs. Proposed four paste windows at 64% total.
- **marking** — M31865 and lower left plus from both photos. Exclude date, lot and country of origin. p. 25 ordering table.
- **model reference** — Drawing-based T2055+5 in place of missing 3.25 EP STEP. Chamfer per p. 1, edges and lettering illustrative.
- **orientation** — Top view pin 1 lower left on bottom row by plus. Adafruit photos rotated clockwise to read.
- **package reference** — T2055+5 TQFN. Exclude AAP SSOP. ATP+ selected, confirm packaging.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus` |
| Type | IC |
| Package / style | tqfn 20 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | SPI |
| Reference resistance | 350 ohm to 10 kohm |
| Sensor | 2, 3 or 4 wire platinum RTD |
| Supply | 3.0&#x2013;3.6 V analog and digital |
| Temperature | &#x2212;40 to +125 &#x00B0;C |





## Engineering drawings


[![Analog Devices MAX31865ATP+ platinum RTD to digital converter TQFN-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.25 mm |
| Exposed Pad Width | 3.25 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.65 mm |
| Length | 5.0 mm |
| Maximum Height | 0.8 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX31865ATP+` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | BIAS | output |
| 2 | REFIN+ | input |
| 3 | REFIN- | input |
| 4 | ISENSOR | passive |
| 5 | FORCE+ | output |
| 6 | FORCE2 | input |
| 7 | RTDIN+ | input |
| 8 | RTDIN- | input |
| 9 | FORCE- | passive |
| 10 | GND2 | power_in |
| 11 | SDI | input |
| 12 | SCLK | input |
| 13 | ~{CS} | input |
| 14 | SDO | output |
| 15 | DGND | power_in |
| 16 | GND1 | power_in |
| 17 | NC | no_connect |
| 18 | ~{DRDY} | output |
| 19 | DVDD | power_in |
| 20 | VDD | power_in |
| 21 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.analog.com/en/products/max31865.html)



Maxim MAX31865 pp. 1&#x2013;2, 8, 25. ADI 21-0140 AM pp. 1&#x2013;2 package.pdf, 90-0010 C footprint.pdf and Adafruit 3328-10 photo.jpg and 3648-11 reference.jpg in queue/301_600/evidence/560/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `rtd_converter` |
| 5 | `tqfn_20` |
| 14 | `analog_devices` |
| 15 | `max31865atp_plus` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus)



[Browse this category](../../navigation/electronic/ic/sensor/rtd_converter/tqfn_20/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).