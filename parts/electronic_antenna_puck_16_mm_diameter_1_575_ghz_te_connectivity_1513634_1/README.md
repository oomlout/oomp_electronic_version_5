# TE Connectivity 1513634-1 1.575 GHz surface mount GPS puck antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/antenna/puck/16_mm_diameter/1_575_ghz/te_connectivity/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1VFBMT`** or the three words **copy action muffin**.






## Drawing and model handoff

- **assembly** — TE suggests at least 50 mm ground length from feed and top layer ground. Preserve 6 mm overhead and radial clearance. Route 50 &#x03A9; feed with surrounding ground vias. Optional series and shunt pads are board features. Validate match with final enclosure and ground plane.
- **board evidence** — SparkFun GNSS Chip Antenna Evaluation Board Y2 ANT-14308 TE_PUCK. FEED3 runs from S to J2 U.FL, all three grounds connected. Archive TE GPS Puck Antenna ENG_DS_1513634_A.pdf specifies 1513634-1. Board restrict radius 14 mm.
- **dimensions** — Diameter 16.00 &#x00B1;0.10 mm, height 6.05 +0.10/&#x2212;0.05 mm per dimensioned view. Allow 6 mm around and above the housing.
- **land pattern** — TE p. 2 with SparkFun naming. Outer 2.50 squares rotated +60 and &#x2212;60 degrees. 2.40 ground and 1.40 &#x00D7; 1.74 feed. Courtyard conservatively encloses the 6 mm lateral clearance. Provide PCB ground below.
- **marking** — TE p. 2 PN:1513634-1 in the central area. Omit variable production line and logo. Position, typeface and contrast illustrative.
- **model reference** — Use p. 1 photos for open underside, front slot and plated ring. Case relief, conductor shape, contact contours and recesses for display only. No RF simulation.
- **orientation** — Feed end down. Signal S lower right, ground 1 lower left and angled grounds 2 left and 3 right above centre. Rotate p. 2 approximate top drawing clockwise 90 degrees.
- **package reference** — 1513634-1 passive single-band GPS antenna. Use TE p. 2 and source TE_PUCK component-side view.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TE Connectivity |
| OOMP ID | `electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1` |
| Type | Antenna |
| Package / style | puck |
| Outline | 16.0 &#x00D7; 16.0 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency | 1565&#x2013;1585 MHz GPS |
| Impedance | 50 &#x03A9; unbalanced |
| Peak gain | 0 dBi |
| Polarization | RHCP |
| Power handling | 10 W CW |
| Vswr | < 3:1 |





## Engineering drawings


[![TE Connectivity 1513634-1 1.575 GHz surface mount GPS puck antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Diameter | 16.0 mm |
| Height | 6.05 mm |
| Keepout | 6.0 mm |
| Length | 16.0 mm |
| Maximum Height | 6.15 mm |
| Minimum Ground Length From Feed | 50.0 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `1513634-1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | passive |
| 2 | GND | passive |
| 3 | GND | passive |
| S | FEED | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/1513634-1/2391029)



TE Connectivity 4-1773459-2 Rev 03-11 pp. 1&#x2013;2 from SparkFun GNSS evaluation board Documents archive. Dimensions, feed, ground, matching and clearance on p. 2. See captured board listing and distributor photo.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `antenna` |
| 3 | `puck` |
| 4 | `16_mm_diameter` |
| 5 | `1_575_ghz` |
| 14 | `te_connectivity` |
| 15 | `1513634_1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1)



[Browse this category](../../navigation/electronic/antenna/puck/16_mm_diameter/1_575_ghz/te_connectivity/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).