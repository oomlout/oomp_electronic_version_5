# Honeywell MPRLS0025PA00001A 0&#x2013;25 psi absolute I&#x00B2;C MicroPressure sensor with long port

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/pressure/smd_12/honeywell/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3PN1UU`** or the three words **game buzz october**.






## Drawing and model handoff

- **assembly** — Both legacy boards add a &#x00D8;1 mm gauge vent. Review registration, solder mask and tubing clearance. Verify Adafruit fitted suffix before assignment. Avoid port contamination and stress.
- **board evidence** — SparkFun MicroPressure U1 matches nominal array. SS and MISO are single-pad nets. Adafruit U$18 local numbering rotated 180&#x00B0; with row offsets up to 0.059 mm and some differing land sizes. Both have 3.3 V, SDA 2, SCL 3, EOC 8, reset 9, 100 nF supply bypass and 1 nF between 4 and 6.
- **dimensions** — Fig. 10. Base 5 &#x00B1;0.25 square, nominal overall 5.8. Port &#x00D8;2.50 &#x00B1;0.08 with exposed length 3.70 &#x00B1;0.08 mm. Drawing dimensions for reference.
- **land pattern** — Fig. 10 absolute pattern. Rows at &#x00B1;2.10 on 1.27 pitch. Horizontal row pads 0.70 &#x00D7; 0.65 and side pads 0.65 &#x00D7; 0.70. Omit gauge vent.
- **marking** — No top printing seen on C3257154. Use physical flat per Fig. 10. Omit underside H, 1 and variable date and lot legend from display views.
- **model reference** — Green carrier, steel port, two exposed gold features per C3257154. Bore, seam, finish, hole depth and internal gel approximated. Use Fig. 10 flat for orientation.
- **orientation** — Top view with pin 1 lower right at flat on shoulder. Pads 1&#x2013;3 run right to left. Table 13 diagram is viewed from below. SS and MISO left open on I&#x00B2;C, NC 5/11. Reset active low.
- **package reference** — MPRLS long port, 12 underside lands. Absolute version. Suffix 1A selects address 0x18 and transfer A. Exclude breakout suffix B.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Honeywell |
| OOMP ID | `electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a` |
| Type | IC |
| Package / style | smd 12 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bypass | 0.1 &#x00B5;F at VDD and optional 1 nF across VO+ and VO&#x2212; |
| Interface | I&#x00B2;C address 0x18, transfer A maps full scale to 10&#x2013;90% of 2^24 counts |
| Port | 304 stainless steel long port, silicone gel |
| Range absolute | 0&#x2013;25 psi |
| Resolution | 14 bits minimum for transfer A in 24-bit pressure word |
| Supply | 1.8&#x2013;3.6 V DC, 3.3 V typical |
| Temperature | &#x2212;40 to +85 &#x00B0;C operating, 0 to +50 &#x00B0;C compensated |





## Engineering drawings


[![Honeywell MPRLS0025PA00001A 0&#x2013;25 psi absolute I&#x00B2;C MicroPressure sensor with long port A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Base Thickness | 0.6 mm |
| Height | 5.8 mm |
| Lead Pitch | 1.27 mm |
| Length | 5.0 mm |
| Port Length | 3.7 mm |
| Port Outer Diameter | 2.5 mm |
| Terminal Size | 0.56 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MPRLS0025PA00001A` |
| JLCPCB | [`C3257154`](https://jlcpcb.com/partdetail/C3257154) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SS | no_connect |
| 2 | SDA | bidirectional |
| 3 | SCL | input |
| 4 | VO+ | passive |
| 5 | NC | no_connect |
| 6 | VO- | passive |
| 7 | MISO | no_connect |
| 8 | EOC | output |
| 9 | ~{RES} | input |
| 10 | VSS | power_in |
| 11 | NC | no_connect |
| 12 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Honeywell 32332628-F-EN via SparkFun. Order example p. 7, pads p. 12, I&#x00B2;C wiring p. 13 and absolute long port p. 20. SparkFun guide names this order. Adafruit 3965 confirms MPRLS range and I&#x00B2;C address. See queue/601_1100/evidence/698/guides.json.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `pressure` |
| 5 | `smd_12` |
| 14 | `honeywell` |
| 15 | `mprls0025pa00001a` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a)



[Browse this category](../../navigation/electronic/ic/sensor/pressure/smd_12/honeywell/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).