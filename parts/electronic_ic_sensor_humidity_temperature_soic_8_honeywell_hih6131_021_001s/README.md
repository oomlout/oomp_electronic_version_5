# Honeywell HIH6131-021-001S filtered I&#x00B2;C humidity and temperature sensor SOIC-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/soic_8/honeywell/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2S3E5P`** or the three words **elder badge inform**.






## Drawing and model handoff

- **assembly** — Keep mesh exposed and uncontaminated. Check host solder overlap. Bypass VCORE to VSS with 0.1 &#x00B5;F and VDD with 0.22 &#x00B5;F. Provide I&#x00B2;C pull-ups and leave unused alarms open. Filter is condensation resistant. Avoid liquid exposure.
- **board evidence** — SparkFun HIH6130 breakout U1 names HIH6131 in EAGLE. Pins 1 N$1, 2 GND, 3 SCL, 4 SDA, 5 AL_H, 6 AL_L, 7 open and 8 VCC match I&#x00B2;C. SOIC8 host pads 0.6096 &#x00D7; 2.2098 on 5.2324 row centres. Confirm fitted filter option against BOM.
- **dimensions** — Fig. 4 reference dimensions in mm. 4.90 &#x00D7; 3.90 mould, span 6.00, seating gap 0.15, overall height 2.055, 1.27 pitch, lead width 0.41 and thickness 0.203.
- **land pattern** — Use Fig. 4 I&#x00B2;C pinout and dedicated reference land pattern. Two rows 4.90 mm apart. Eight 0.61 &#x00D7; 2.03 lands with 1.27 mm pitch.
- **marking** — HIH6131 photograph on p. 2 and DigiKey exact order image show the exposed mesh surrounded by a dark bezel. No fixed top text visible. Do not add text or a pin dot.
- **model reference** — Fig. 4 SOIC section and exact photo. Offset round opening, hydrophobic screen and underlying sensor. Mesh pitch, colours, aperture size and lead bends illustrative.
- **orientation** — Fig. 4 top view, pins 1&#x2013;4 along bottom left to right. Filter aperture displaced towards pin 1/8 end. Verify orientation with reel drawing.
- **package reference** — HIH6131-021-001S, filtered I&#x00B2;C SOIC-8, five samples on tape per p. 13. Board does not specify packing. HIH6130 lacks the hydrophobic filter and -000 denotes SPI.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Honeywell |
| OOMP ID | `electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s` |
| Type | IC |
| Package / style | soic 8 |
| Outline | 4.9 &#x00D7; 6.0 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Compensated humidity | 10&#x2013;90 %RH |
| Humidity | 0&#x2013;100 %RH operating, non-condensing. &#x00B1;4 %RH accuracy and &#x00B1;5 %RH total error band over the compensated range. |
| Interface | I&#x00B2;C, 14-bit humidity and temperature, high and low alarm outputs |
| Supply | 2.3&#x2013;5.5 V |
| Temperature | &#x2212;25 to +85 &#x00B0;C operating, compensated 5&#x2013;50 &#x00B0;C, &#x00B1;0.5 &#x00B0;C typical accuracy in compensated range |





## Engineering drawings


[![Honeywell HIH6131-021-001S filtered I&#x00B2;C humidity and temperature sensor SOIC-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 1.905 mm |
| Body Width | 3.9 mm |
| Height | 2.055 mm |
| Lead Pitch | 1.27 mm |
| Length | 4.9 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `HIH6131-021-001S` |
| JLCPCB | [`C17494367`](https://jlcpcb.com/partdetail/C17494367) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCORE | passive |
| 2 | VSS | power_in |
| 3 | SCL | input |
| 4 | SDA | bidirectional |
| 5 | AL_H | output |
| 6 | AL_L | output |
| 7 | NC | no_connect |
| 8 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Honeywell HumidIcon HIH6100 Series pp. 2, 7&#x2013;9, 11 and 13 via LCSC C17494367. DigiKey 5864191 photo in queue/301_600/evidence/573/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `humidity_temperature` |
| 5 | `soic_8` |
| 14 | `honeywell` |
| 15 | `hih6131_021_001s` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s)



[Browse this category](../../navigation/electronic/ic/sensor/humidity_temperature/soic_8/honeywell/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).