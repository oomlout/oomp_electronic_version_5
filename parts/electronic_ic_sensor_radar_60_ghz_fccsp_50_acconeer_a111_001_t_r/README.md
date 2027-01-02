# Acconeer A111-001-T&R 60 GHz pulsed coherent radar, fcCSP-50

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/sensor/radar_60_ghz/fccsp_50/acconeer/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3RTANY`** or the three words **gaze lesson sentence**.






## Drawing and model handoff

- **assembly** — Review uninterrupted top ground plane and enclosure radar window per section 9. MSL 3, maximum two reflows.
- **board evidence** — SparkFun U1 IC-14498, J1 tied to 1.8 V with J9/K9. H10/J10 at Y1. SPI, ENABLE and INTERRUPT via U4.
- **dimensions** — 5.20 &#x00D7; 5.50 &#x00D7; 0.88 nominal. &#x00D8;0.30 balls at 0.50 pitch.
- **land pattern** — All 50 &#x00D8;0.30 mm round source lands checked against top map. A9 is CTRL, validly tied to ground on this board.
- **marking** — Page 5 shows lower-case acconeer logo clockwise in board orientation. Illustrative plain lettering. No XX product code or YYYY lot inferred from placeholders or board photo.
- **model reference** — Figures 11.2&#x2013;4, 0.23 ball exposure within mechanical table range. Folded antenna silhouettes and colours approximate.
- **orientation** — Top view A at top, 1 left. Triangle at missing A1, nearest pads A2 and B1 both NC.
- **package reference** — Acconeer fcCSP50, 10 &#x00D7; 10 partially populated ball matrix, table 4.1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Acconeer |
| OOMP ID | `electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r` |
| Type | IC |
| Package / style | fccsp 50 |
| Outline | 5.2 &#x00D7; 5.5 mm |
| Documented pins | 50 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Carrier | 60 GHz |
| Interface | SPI with mandatory interrupt |
| Supply | 1.71&#x2013;1.89 V on VIO rails, VIO_1 and VIO_2 must not exceed VIO_3 |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Acconeer A111-001-T&R 60 GHz pulsed coherent radar, fcCSP-50 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Ball Diameter | 0.3 mm |
| Height | 0.88 mm |
| Length | 5.2 mm |
| Pitch | 0.5 mm |
| Width | 5.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `A111-001-T&R` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A2 | NC | no_connect |
| A3 | GND | power_in |
| A4 | GND | power_in |
| A5 | GND | power_in |
| A6 | GND | power_in |
| A7 | GND | power_in |
| A8 | GND | power_in |
| A9 | CTRL | bidirectional |
| B1 | NC | no_connect |
| B10 | GND | power_in |
| B2 | GND | power_in |
| B9 | GND | power_in |
| C1 | GND | power_in |
| C10 | GND | power_in |
| C2 | VIO_1a | power_in |
| C9 | VIO_2a | power_in |
| D1 | VIO_1b | power_in |
| D10 | VIO_2b | power_in |
| D2 | GND | power_in |
| D9 | GND | power_in |
| E1 | GND | power_in |
| E10 | GND | power_in |
| E2 | GND | power_in |
| E9 | GND | power_in |
| F1 | GND | power_in |
| F10 | ENABLE | input |
| F2 | GND | power_in |
| F9 | GND | power_in |
| G1 | GND | power_in |
| G10 | GND | power_in |
| H1 | GND | power_in |
| H10 | XOUT | output |
| H2 | GND | power_in |
| H9 | GND | power_in |
| J1 | VBIAS | power_in |
| J10 | XIN | input |
| J2 | ~{SPI_SS} | input |
| J3 | GND | power_in |
| J5 | GND | power_in |
| J6 | GND | power_in |
| J8 | GND | power_in |
| J9 | VIO_3a | power_in |
| K2 | SPI_CLK | input |
| K3 | SPI_MISO | output |
| K4 | GND | power_in |
| K5 | GND | power_in |
| K6 | SPI_MOSI | input |
| K7 | GND | power_in |
| K8 | INTERRUPT | output |
| K9 | VIO_3b | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-pulsed-radar-breakout-a111.html)



A111 v2.9 pp. 5, 7&#x2013;10, 22&#x2013;23, 31&#x2013;33. Reel option selected vs TY tray. SparkFun SEN-16826.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `sensor` |
| 4 | `radar_60_ghz` |
| 5 | `fccsp_50` |
| 14 | `acconeer` |
| 15 | `a111_001_t_r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r)



[Browse this category](../../navigation/electronic/ic/sensor/radar_60_ghz/fccsp_50/acconeer/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).