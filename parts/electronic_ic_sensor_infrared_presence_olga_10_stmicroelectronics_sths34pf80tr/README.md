# ST STHS34PF80 infrared presence and motion sensor, 80&#x00B0; field of view

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/infrared_presence/olga_10/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7IHZDZ`** or the three words **scene nephew gift**.






## Drawing and model handoff

- **assembly** — No wash or vapor phase. Dry reflow, no side wetting. Protect filter and vent. Check TN0018, aperture clearance and thermal isolation. Confirm obsolete supply.
- **board evidence** — Adafruit 6426 U1 exact manufacturer order. All ten lands and nets agree. Pin 2 RES grounded, 3 high selects I2C, 5 NC open, 6 and 9 at 3.3 V, 7 and 8 GND. SCL on 1, SDA on 4, INT on 10.
- **dimensions** — Fig. 17 body 3.2 x 4.2 &#x00B1;0.1, 1.455 maximum height used for envelope. Square filter opening 1.5 &#x00B1;0.015. Terminals 0.35 x 0.25.
- **land pattern** — Adafruit U1 0.45 x 0.30 pads at 0.50 pitch. Rows 2.55 apart match Fig. 17 centres. Outer edge 0.10 inside body. Check paste, mask and routing per TN0018 before fabrication.
- **marking** — Data sheet illustration shows STHS34PF80. Actual lid in https://cdn-shop.adafruit.com/970x728/6426-04.jpg has two short lines. Fixed code unresolved. Omit all lettering.
- **model reference** — Fig. 17 plus https://cdn-shop.adafruit.com/970x728/6426-01.jpg . Aperture upper left. Cover seam, filter depth, underside 0.1 vent position, locator and material finish illustrative.
- **orientation** — Fig. 17 bottom pin 1 upper right mirrors to upper left in top view. Fig. 2 bottom is rotated 180 degrees. Window centre 0.35 left and 0.85 above centre in top view.
- **package reference** — OLGA-10L. Optical filter offset. No exposed ground pad. Design for unsealed package.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr` |
| Type | IC |
| Package / style | olga 10 |
| Outline | 3.2 &#x00D7; 4.2 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Field of view | 80&#x00B0; |
| Interface | I2C or 3-wire SPI |
| Lifecycle | Product page labelled obsolete. Check availability. |
| Rate | 0.25&#x2013;30 Hz or one-shot |
| Supply | 1.7 to 3.6 V |
| Temperature | -40 to +85 C |
| Wavelength | 5 to 20 &#x00B5;m |





## Engineering drawings


[![ST STHS34PF80 infrared presence and motion sensor, 80&#x00B0; field of view A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.455 mm |
| Height Max | 1.455 mm |
| Length | 3.2 mm |
| Pitch | 0.5 mm |
| Vent Diameter | 0.1 mm |
| Width | 4.2 mm |
| Window Side | 1.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `STHS34PF80TR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SCL/SPC | input |
| 2 | RES_GND | passive |
| 3 | CS | input |
| 4 | SDA/SDIO | bidirectional |
| 5 | NC | no_connect |
| 6 | VDD | power_in |
| 7 | GND | power_in |
| 8 | GND | power_in |
| 9 | VDD | power_in |
| 10 | INT | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.st.com/en/mems-and-sensors/sths34pf80.html)



ST DS13916 Rev 2 July 2023 pp. 1, 4&#x2013;5, 19 and 34. Prior saved PDF hash verified. Tape and reel. Board copper sizes from Adafruit U1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `infrared_presence` |
| 5 | `olga_10` |
| 14 | `stmicroelectronics` |
| 15 | `sths34pf80tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr)



[Browse this category](../../navigation/electronic/ic/sensor/infrared_presence/olga_10/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).