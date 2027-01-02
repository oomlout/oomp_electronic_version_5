# GlobalTop FGPMMOPA6H GPS module with ceramic patch antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/gps/globaltop/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`46L89H`** or the three words **hen pond habit**.






## Drawing and model handoff

- **assembly** — Keep antenna horizontal with clear sky view. Keep NC pins open. NRESET active low, float if unused. EX_ANT carries RF input and DC output. Check active antenna load, detection and bias on pp. 15&#x2013;17 before connecting.
- **board evidence** — Rank 28. All 11 match pin order and Y spacing. Five use X &#x00B1;8 and six use &#x00B1;7.5 mm. All use 3 mm relief rather than 1.20 mm, six centred at (+0.50, &#x2212;0.85) mm. Confirm feed clearance and module revision.
- **dimensions** — 16 &#x00D7; 16 mm. Use 5.2 mm overall including the feed dome per p. 10. The 4.7 mm summary dimension on p. 17 stops at the patch face. Assembly tolerance &#x00B1;0.2 mm.
- **land pattern** — P. 11 top view. Two rows of ten 2 &#x00D7; 1 mm lands at X &#x00B1;8 mm, pitch 1.5 mm. &#x00D8;1.20 mm clearance at X +0.20, Y &#x2212;0.80 mm. Centre origin, positive Y down.
- **marking** — GTPA013 below feed in V0A cover photograph. Antenna sample only. Do not assume all revisions share it. Underside revision, logo and production details omitted.
- **model reference** — Front and rear photos p. 1, outline p. 10. Gold castellations, green substrate, shield, tan ceramic and silver patch. Tuning cuts, feed profile and individual layer detail illustrative.
- **orientation** — Top view, pin 1 VCC at upper left. Pin 10 RX at lower left, 11 EX_ANT lower right, 20 NC upper right. Display rotated 90&#x00B0; counterclockwise.
- **package reference** — 20-pin castellated GPS receiver with ceramic patch antenna and shielding cover.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | GlobalTop |
| OOMP ID | `electronic_module_gps_globaltop_fgpmmopa6h` |
| Type | Module |
| Package / style | gps |
| Outline | 16.0 &#x00D7; 16.0 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backup | 2.0&#x2013;4.3 V, typically 3.0 V. Leave open if unused. |
| Current | 25 mA acquisition, 20 mA tracking at 3.3 V and 1 Hz |
| Receiver | GPS L1 1575.42 MHz, 66 channels, 1 Hz default, up to 10 Hz |
| Serial | TTL UART 9600 bps default. 1PPS 2.8 V CMOS output. |
| Supply | 3.0&#x2013;4.3 V, typically 3.3 V. Ripple below 50 mVpp. |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![GlobalTop FGPMMOPA6H GPS module with ceramic patch antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Clearance Hole Diameter | 1.2 mm |
| Height | 5.2 mm |
| Length | 16.0 mm |
| Patch Size | 15.0 mm |
| Patch Thickness | 2.5 mm |
| Pitch | 1.5 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `FGPMMOPA6H` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VCC | passive |
| 2 | NRESET | passive |
| 3 | GND | passive |
| 4 | VBACKUP | passive |
| 5 | 3D-FIX | passive |
| 6 | NC | passive |
| 7 | NC | passive |
| 8 | GND | passive |
| 9 | TX | passive |
| 10 | RX | passive |
| 11 | EX_ANT | passive |
| 12 | GND | passive |
| 13 | 1PPS | passive |
| 14 | RTCM | passive |
| 15 | NC | passive |
| 16 | NC | passive |
| 17 | NC | passive |
| 18 | NC | passive |
| 19 | GND | passive |
| 20 | NC | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.adafruit.com/adafruit-ultimate-gps/downloads)



GlobalTop FGPMMOPA6H preliminary datasheet V0A, 2012-01-31. Cover, mechanical views p. 10, layout p. 11, pin descriptions pp. 13&#x2013;15 and ratings pp. 16&#x2013;17. Local reference only. Check redistribution rights before publishing.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_gps_globaltop_fgpmmopa6h)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `gps` |
| 14 | `globaltop` |
| 15 | `fgpmmopa6h` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_gps_globaltop_fgpmmopa6h.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_gps_globaltop_fgpmmopa6h.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_gps_globaltop_fgpmmopa6h)



[Browse this category](../../navigation/electronic/module/gps/globaltop/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).