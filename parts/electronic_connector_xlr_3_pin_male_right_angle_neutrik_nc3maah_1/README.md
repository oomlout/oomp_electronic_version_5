# Neutrik NC3MAAH-1 3-pole male XLR chassis receptacle, horizontal PCB mount

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/xlr/3_pin/male/right_angle/neutrik/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8L4V5Q`** or the three words **swing pair hedgehog**.






## Drawing and model handoff

- **assembly** — Verify panel bond to GND-ISO is intended. Check panel tolerances, peg fit, copper clearance and assembly side before substituting the KiCad pattern.
- **board evidence** — SparkFun ESP32 Thing Plus DMX to LED Shield J4 R270 CONN-14141. Original library names NC3MAAH-1. Pin 1 GND-ISO, 2 B/D&#x2212;, 3 A/D+. Original locator drills &#x00D8;1.8 vs Neutrik and KiCad &#x00D8;1.6, and smaller original annular pads.
- **dimensions** — Panel cutout rear view &#x00D8;22 minimum, two holes &#x00D8;3.2 minimum on opposite corners of a 19.8 square. Flange 25.3 &#x00D7; 25.3, rear depth 18.5, projection 2.7. Estimated 3.5 below board included in display height.
- **land pattern** — KiCad horizontal master rotated 180 degrees for drawing view. From panel rear centreline with Y into PCB, pin 1 (+3.81,17.78), 2 (&#x2212;3.81,17.78), 3 (0,17.78). &#x00D8;1.2 for 3, &#x00D8;1.6 for 1, 2 and locators (&#x2212;3.81,3.81), (+3.81,8.89).
- **marking** — NEUTRIK and contact numbers in relief per face view. Plain type approximation, round logo omitted.
- **model reference** — Black barrel and gold coloured pins per product photo, facing &#x2212;Y. Pin tips, bore, flange transitions, retention spring, solder tails and peg lengths approximated for display.
- **orientation** — Mating face with key at top. Pin 1 left, 2 right and 3 below. On PCB component view with panel at top the three terminals run 2, 3, 1 from left to right.
- **package reference** — Horizontal male A series, Neutrik ST-NC3MAAH-1 index B, single sheet. Pin 1 includes chassis ground.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Neutrik |
| OOMP ID | `electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1` |
| Type | Connector |
| Package / style | xlr |
| Outline | 25.3 &#x00D7; 21.2 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance max mohm | 6 |
| Contacts | Brass CuZn35Pb2 |
| Current per contact a | 6 |
| Grounding | Pin 1 to front panel and mating connector shell |
| Operating temperature | &#x2212;30 to +80 &#x00B0;C |
| Rated voltage | <50 V |
| Shell | POM, PA 6.6 30% GR |





## Engineering drawings


[![Neutrik NC3MAAH-1 3-pole male XLR chassis receptacle, horizontal PCB mount A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Behind Panel Depth | 18.5 mm |
| Body Diameter | 21.9 mm |
| Estimated Pin Protrusion | 3.5 mm |
| Flange Height | 25.3 mm |
| Height | 28.8 mm |
| Length | 25.3 mm |
| Mounting Hole Diameter Min | 3.2 mm |
| Mounting Spacing X | 19.8 mm |
| Mounting Spacing Y | 19.8 mm |
| Nose Projection | 2.7 mm |
| Panel Opening Diameter Min | 22 mm |
| Width | 21.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NC3MAAH-1` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1+G | passive |
| 2 | 2 | passive |
| 3 | 3 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.neutrik.com/en/product/nc3maah-1)



Neutrik ST-NC3MAAH-1 index B, page 1. Manufacturer specifies pin 1 bonded directly to the mating shell and front panel. Use the component side view for the PCB.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `xlr` |
| 4 | `3_pin` |
| 5 | `male` |
| 6 | `right_angle` |
| 14 | `neutrik` |
| 15 | `nc3maah_1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1)



[Browse this category](../../navigation/electronic/connector/xlr/3_pin/male/right_angle/neutrik/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).