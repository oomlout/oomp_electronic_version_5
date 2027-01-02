# InvenSense ICS-40180 analog MEMS microphone, bottom port LGA-5

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/microphone/analog_bottom_port/lga_5/invensense/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7OJ8BA`** or the three words **shadow version stereo**.






## Drawing and model handoff

- **assembly** — Use 1.5&#x2013;3.63 V at the mic and verify amplifier supply limits. Check port alignment, stencil, acoustic seal and solder mask. Prevent flux, vacuum nozzle or wash from entering port.
- **board evidence** — SparkFun BOB-18011 U2 R270 IC-15819. EAGLE origin at port. Translate X +0.71 for centred body. GND pad 3 is a polygon ring with a small anchor. Pads 2 and 4 GND. Pin 1 via C1 4.7 &#x00B5;F to amplifier, 5 VCC with C4 0.1 &#x00B5;F. Original paste arcs differ from Fig. 12.
- **dimensions** — 3.50 &#x00D7; 2.65 &#x00D7; 0.98 mm &#x00B1;0.10. Cap 3.20 &#x00D7; 2.35 &#x00B1;0.04. Substrate incl. pads 0.23. Inlet &#x00D8;0.25 &#x00B1;0.05 at X +0.71.
- **land pattern** — Figs. 11&#x2013;12. Copper 0.522 &#x00D7; 0.725 with 0.422 &#x00D7; 0.625 paste. Ring OD 1.625 ID 1.025. Paste ID 1.125 with 0.10 gaps on both axes. Clear &#x00D8;0.90 NPTH per board within 0.5&#x2013;1 recommended.
- **marking** — Fig. 14 rotated 180 degrees to put pin 1 dot lower left. Print only 180. Omit YYXXX date and lot. BOB-18011 image supports silver finish only.
- **model reference** — Figs. 13&#x2013;14. Approximate cap radii, index, engraving, underside finish and cavity depth. Port through substrate only.
- **orientation** — Fig. 2 rotated clockwise, terminal side down. OUTPUT 1 lower left, VDD 5 upper left, GND 2 and 4 beside them. Ground ring 3 at right. Do not mirror bottom drawing into copper.
- **package reference** — ICS-40180 LGA_CAV 5-terminal microphone, Figs. 11&#x2013;14. Bottom sound inlet.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | InvenSense |
| OOMP ID | `electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180` |
| Type | Sensor |
| Package / style | microphone |
| Outline | 3.5 &#x00D7; 2.65 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Output | Analog, 350 &#x03A9;, DC offset 0.7 V |
| Overload point | 124 dB SPL at 10% THD |
| Sensitivity | &#x2212;38 &#x00B1;1 dBV at 1 kHz and 94 dB SPL |
| Signal to noise | 65 dBA |
| Supply current | 210 &#x00B5;A typical at 3.3 V |
| Supply voltage | 1.5 to 3.63 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![InvenSense ICS-40180 analog MEMS microphone, bottom port LGA-5 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Acoustic Port Diameter | 0.25 mm |
| Cap Height | 0.75 mm |
| Cap Length | 3.2 mm |
| Cap Width | 2.35 mm |
| Height | 0.98 mm |
| Length | 3.5 mm |
| Maximum Height | 1.08 mm |
| Pcb Aperture Maximum | 1.0 mm |
| Pcb Aperture Minimum | 0.5 mm |
| Port Offset X | 0.71 mm |
| Width | 2.65 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ICS-40180` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OUTPUT | output |
| 2 | GND | power_in |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-analog-mems-microphone-breakout-ics-40180.html)



InvenSense DS-000021 Rev 1.2 via SparkFun BOB-18011. Specifications pp. 3&#x2013;4, pin table p. 6, application p. 8, copper and stencil p. 10, package and marking p. 12. Ignore stale ADMP401 description in EAGLE.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `microphone` |
| 4 | `analog_bottom_port` |
| 5 | `lga_5` |
| 14 | `invensense` |
| 15 | `ics_40180` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180)



[Browse this category](../../navigation/electronic/sensor/microphone/analog_bottom_port/lga_5/invensense/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).