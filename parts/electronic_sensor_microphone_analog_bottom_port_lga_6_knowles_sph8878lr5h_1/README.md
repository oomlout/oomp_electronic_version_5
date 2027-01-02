# Knowles SPH8878LR5H-1 analog differential MEMS microphone, bottom port, LGA-6

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/microphone/analog_bottom_port/lga_6/knowles/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3W9DMG`** or the three words **glow stable safe**.






## Drawing and model handoff

- **assembly** — Check annular clearance and stencil with fabricator. Keep port open, align enclosure and gasket. Verify supply for microphone and amplifier separately. Do not wash or expose port to pressure.
- **board evidence** — SparkFun breakout U3 IC-16576. Original origin at PCB port with &#x00D8;0.9 drill. 1 via C1 4.7 &#x00B5;F to amplifier path, 2/3/4 grounded, 5 VCC with C4 100 nF, 6 to OUT&#x2212; test point. &#x00B1;0.818 original columns.
- **dimensions** — X 2.65, Y 3.50, H 1.26, each &#x00B1;0.10. Port &#x00D8;0.325 &#x00B1;0.05 centred 1.04 from lower edge. Substrate 0.25 thick.
- **land pattern** — Port at 0,+0.71. Page 6 ring OD 1.625 ID 1.025, four paste sectors with 0.20 gaps. &#x00D8;0.70 NPTH selected within 0.6&#x2013;1.0. Pad 1 at &#x2212;0.8175,&#x2212;1.345 from example lands.
- **marking** — Page 7 shows date, internal code, factory and job matrix. Omit traceability content. Pin-one indicator only, approximate.
- **model reference** — Use p. 6 cap 2.432 &#x00D7; 3.282 and BOB-19389 photo for warm metal finish. Fillets, metallization thickness and indicator stylised.
- **orientation** — Pin 1 OUT+ upper left, 5 VDD upper right, 6 OUT&#x2212; between them. Ground 2, 4 and acoustic ring 3.
- **package reference** — Knowles Lovato LGA-6, analog bottom port. Use p. 6 land pattern in top view, not mirrored underside.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Knowles |
| OOMP ID | `electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1` |
| Type | Sensor |
| Package / style | microphone |
| Outline | 2.65 &#x00D7; 3.5 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 250 &#x00B5;A typical at 2.75 V and 100 &#x00B5;A at 1.8 V |
| Output | Analog differential or single ended. AC couple with load &#x2265;10 k&#x03A9;. |
| Sensitivity | &#x2212;38 dBV/Pa differential, &#x2212;44 dBV/Pa single ended at 1 kHz |
| Snr | 67 dBA typical in normal mode |
| Supply | Normal 2.3 to 3.6 V, low power 1.6 to 1.9 V |





## Engineering drawings


[![Knowles SPH8878LR5H-1 analog differential MEMS microphone, bottom port, LGA-6 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Acoustic Port Diameter | 0.325 mm |
| Body Tolerance | 0.1 mm |
| Height | 1.26 mm |
| Length | 2.65 mm |
| Pcb Sound Hole Diameter | 0.7 mm |
| Substrate Thickness | 0.25 mm |
| Width | 3.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SPH8878LR5H-1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OUT+ | output |
| 2 | GND | power_in |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | VDD | power_in |
| 6 | OUT- | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-analog-mems-microphone-breakout-sph8878lr5h-1.html)



Knowles SPH8878LR5H-1 Lovato rev A pp. 2&#x2013;3, 6&#x2013;7 via SparkFun BOB-19389. Photo shows metal lid. Reel suffix -6 on p. 7 is separate from model.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `microphone` |
| 4 | `analog_bottom_port` |
| 5 | `lga_6` |
| 14 | `knowles` |
| 15 | `sph8878lr5h_1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1)



[Browse this category](../../navigation/electronic/sensor/microphone/analog_bottom_port/lga_6/knowles/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).