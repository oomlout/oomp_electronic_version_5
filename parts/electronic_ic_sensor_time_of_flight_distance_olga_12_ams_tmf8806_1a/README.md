# ams TMF8806-1A time-of-flight distance sensor with VCSEL, OLGA-12

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/time_of_flight_distance/olga_12/ams/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`897ELL`** or the three words **squeeze pupil front**.






## Drawing and model handoff

- **assembly** — Check rail tolerance, 0.1 &#x00B5;F close to each supply and common grounds. Verify GPIO0 high at startup for 3.3 V I/O, INT pullup, GPIO1 termination, EN sequencing, firmware and optical calibration.
- **board evidence** — Adafruit TMF8806 U2 TMF880X. Copper matches Fig. 29 including rotation. 1/7/12 3.3 V, 2/8/11 ground, 3/10 GPIO0/1, 4 INT, 5/6 SCL/SDA, 9 EN.
- **dimensions** — Fig. 30. Optical module 3.60 &#x00D7; 2.20 &#x00D7; 1.00 (+0.07/&#x2212;0.08 height). 0.35 &#x00D7; 0.575 contacts at &#x00B1;0.737 centre offset. TX &#x2212;1.204, RX +0.742 along long axis.
- **land pattern** — Fig. 29 lands 0.575 &#x00D7; 0.35, &#x00B1;0.738 offset, pitch 0.60 with long axis vertical. KiCad AMS_OLGA12 for TMF882x uses 0.82 pitch and cannot substitute.
- **marking** — Ordering p. 7 lists five-digit tracecode but Fig. 30 note 5 specifies eight digits underneath. Length unresolved. Blank top with recessed pin-one index per ams product image photo.webp. Omit tracecode.
- **model reference** — DS001097 Fig. 30. Model truncated circular TX opening and 0.96 diameter RX opening. Lens depth, substrate split, dimple and optical colours illustrative.
- **orientation** — Fig. 30 top view pin 1 lower left, TX on left. KiCad footprint rotated clockwise so pin 1 upper left and TX at top. Keep optical paths clear.
- **package reference** — TMF8806-1A 5000 per 13-inch reel, Q65113A8036 per ams OSRAM listing. Small-reel 1AM and original board packing not inferred.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ams |
| OOMP ID | `electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8806_1a` |
| Type | IC |
| Package / style | olga 12 |
| Outline | 3.6 &#x00D7; 2.2 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | I&#x00B2;C and open-drain INT, active-high EN |
| Range | Up to 10000 mm per general description, subject to target and ambient conditions |
| Supply voltage | VDD, VDDC and VDDV 2.7 to 3.5 V, 3.1 V typical |
| Temperature | &#x2212;40 to 70 &#x00B0;C free air, up to 85 &#x00B0;C under Table 4 conditions |





## Engineering drawings


[![ams TMF8806-1A time-of-flight distance sensor with VCSEL, OLGA-12 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Lead Pitch | 0.6 mm |
| Length | 3.6 mm |
| Width | 2.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TMF8806-1A` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDDC | power_in |
| 2 | GNDC | power_in |
| 3 | GPIO0 | bidirectional |
| 4 | INT | open_collector |
| 5 | SCL | input |
| 6 | SDA | bidirectional |
| 7 | VDD | power_in |
| 8 | GND | power_in |
| 9 | EN | input |
| 10 | GPIO1 | bidirectional |
| 11 | GNDV | power_in |
| 12 | VDDV | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://ams-osram.com/products/sensor-solutions/direct-time-of-flight-sensors-dtof/ams-tmf8806-1d-time-of-flight-sensor)



ams DS001097 v4-00 pp. 4, 6&#x2013;7, 9, 69, 71. Manufacturer TMF8806 product image under queue/301_600/evidence/590/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8806_1a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `time_of_flight_distance` |
| 5 | `olga_12` |
| 14 | `ams` |
| 15 | `tmf8806_1a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8806_1a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8806_1a.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_time_of_flight_distance_olga_12_ams_tmf8806_1a)



[Browse this category](../../navigation/electronic/ic/sensor/time_of_flight_distance/olga_12/ams/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).