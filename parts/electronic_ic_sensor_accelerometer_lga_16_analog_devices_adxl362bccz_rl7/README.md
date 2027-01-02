# Analog Devices ADXL362BCCZ-RL7 micropower three-axis SPI accelerometer LGA-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lga_16/analog_devices/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7PRXIN`** or the three words **shift ahead pencil**.






## Drawing and model handoff

- **assembly** — Review existing land overlap and confirm USI mode and programming header sharing before assembly. Do not swap 6 and 7 by net name. Ground all three GND pads. Leave NC open, RES open or grounded. Check sensor axes and reflow profile p. 6.
- **board evidence** — Wake on Shake U1. Original board and schematic hashes match. ADXL362-1:1 is the EAGLE package. Converted board missing. P$1 and P$14 to 3.3V, P$12/13/16 GND, P$4 SCK, P$8 N$7, P$11 INT1. Net MISO connects ATtiny2313A PB6/DO to P$6 MOSI. Net MOSI connects PB5/DI to P$7 MISO. The signal directions agree for USI controller mode.
- **dimensions** — Fig. 54. Body 3.25 &#x00D7; 3.00, each &#x00B1;0.10 mm. Height 1.06 nominal, 1.00&#x2013;1.14. Five contacts on each short edge, 0.475 &#x00D7; 0.25, and three on each long edge, 0.25 &#x00D7; 0.35. Pitch 0.50 mm.
- **land pattern** — KiCad Analog LGA matches Fig. 53, land sizes 0.925 &#x00D7; 0.30 and 0.30 &#x00D7; 0.80 mm, overall 3.50 &#x00D7; 3.35. SparkFun uses 0.9524 and 0.8508 mm lengths, centres further out by 0.1387 and 0.127 mm respectively.
- **marking** — C192252 exact order front photograph. Horizontal 362B to the right of the index dot in the first line. Omit both lower production lines.
- **model reference** — CC-16-4 top orientation with asymmetric land lengths per Fig. 54. Thin substrate, finish and index position illustrative.
- **orientation** — Top view pin 1 at upper left. Positive X towards pin 15, positive Y towards pin 3, positive Z outward (Figs. 51&#x2013;52).
- **package reference** — CC-16-4, 1500-piece reel per p. 47. Source U1 identifies ADXL362 without packing suffix.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Analog Devices |
| OOMP ID | `electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7` |
| Type | IC |
| Package / style | lga 16 |
| Outline | 3.25 &#x00D7; 3.0 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 1.8 &#x00B5;A typical at 100 Hz and 2 V |
| Interface | SPI, 12-bit acceleration, two multifunction interrupts |
| Range | &#x00B1;2, &#x00B1;4 or &#x00B1;8 g |
| Supply | VS 1.6&#x2013;3.5 V, VDDIO 1.6 V to VS |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Analog Devices ADXL362BCCZ-RL7 micropower three-axis SPI accelerometer LGA-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.06 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.25 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADXL362BCCZ-RL7` |
| JLCPCB | [`C192252`](https://jlcpcb.com/partdetail/C192252) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDDIO | power_in |
| 2 | NC | no_connect |
| 3 | RES | passive |
| 4 | SCLK | input |
| 5 | RES | passive |
| 6 | MOSI | input |
| 7 | MISO | output |
| 8 | ~{CS} | input |
| 9 | INT2 | bidirectional |
| 10 | RES | passive |
| 11 | INT1 | bidirectional |
| 12 | GND | power_in |
| 13 | GND | power_in |
| 14 | VS | power_in |
| 15 | NC | no_connect |
| 16 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Analog Devices ADXL362 Rev. G pp. 1, 4, 6&#x2013;7, 45&#x2013;47, Figs. 4, 51&#x2013;54. LCSC C192252 photo in queue/301_600/evidence/571/photo.jpg. Original Wake on Shake EAGLE board and schematic U1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `accelerometer` |
| 5 | `lga_16` |
| 14 | `analog_devices` |
| 15 | `adxl362bccz_rl7` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_accelerometer_lga_16_analog_devices_adxl362bccz_rl7)



[Browse this category](../../navigation/electronic/ic/sensor/accelerometer/lga_16/analog_devices/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).