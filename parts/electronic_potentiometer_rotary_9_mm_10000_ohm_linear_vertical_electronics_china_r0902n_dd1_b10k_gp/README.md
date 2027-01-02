# ECC R0902N-DD1-B10K-GP 10 k&#x03A9; linear vertical potentiometer, 30 mm D shaft

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/potentiometer/rotary/9_mm/10000_ohm/linear/vertical/electronics_china/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8AA6IZ`** or the three words **stairs space penalty**.






## Drawing and model handoff

- **assembly** — Hold assembly pending power and tolerance confirmation, wiper direction, clearance for 30 mm shaft and snap retention in &#x00D8;2.0 board holes. Confirm two common MP tabs are safe on isolated pads.
- **board evidence** — Digital Load VR1 RES-09177 explicitly names COM-09288. POT-PTH-ALPS is a footprint name. Current SKU identifies ECC, original supply unknown. Rotate KiCad 180&#x00B0;: P$1 VDDIOC to 1, P$2 N$15 to 2, P$3 GND to 3. Both frame pads isolated.
- **dimensions** — 9.8 wide &#x00D7; 6.8 mm body height, shaft top 30 &#x00B1;0.5 above board, &#x00D8;6 with 4.5 mm remaining at flat. Depth 12.75 approximate with leads. Snap legs 3.8 below board.
- **land pattern** — Three &#x00D8;1.0 at pitch 2.5. Tab centres &#x00B1;4.4 derived from 10.6 outside minus 1.8 slot width, row offset 7. Reuse KiCad RK09K geometry with oval MP drills in place of rectangular 1.8 &#x00D7; 2.1 openings.
- **marking** — No text visible on COM-09288 top and side. Leave blank. Family underside photos p1 show markings for other resistance values only.
- **model reference** — ECC 2022 p2 bottom option and p4 dimensions, SparkFun photo. Blue case and black D shaft. Flat angle, snap spring profiles, bends and rivets approximate.
- **orientation** — Leads along bottom in model, assumed 1,2,3 left to right. Wiper 2 per circuit p4. Rotate model clockwise for KiCad. Outer ends and CW sense require sample confirmation.
- **package reference** — R0902N-D D1 vertical snap-in. D selects the F type shaft with L30 and F12. R0902N collar per p2. SparkFun SKU specifies B10K-GP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Electronics China |
| OOMP ID | `electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp` |
| Type | Potentiometer |
| Package / style | rotary |
| Outline | 9.8 &#x00D7; 12.75 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Rating note | EAGLE calls for 0.05 W and &#x00B1;20%. The ECC drawing does not state these limits. Confirm with supplier. |
| Resistance ohm | 10000 |
| Taper | Linear (B10K) |





## Engineering drawings


[![ECC R0902N-DD1-B10K-GP 10 k&#x03A9; linear vertical potentiometer, 30 mm D shaft A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Across Flat | 4.5 mm |
| Body Height | 6.8 mm |
| Flat Length | 12.0 mm |
| Height | 33.8 mm |
| Length | 9.8 mm |
| Mount Spacing | 8.8 mm |
| Pitch | 2.5 mm |
| Shaft Diameter | 6.0 mm |
| Shaft Height From Board | 30.0 mm |
| Tab Length | 3.8 mm |
| Terminal Length | 3.1 mm |
| Width | 12.75 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `R0902N-DD1-B10K-GP` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | End_1 | passive |
| 2 | Wiper | passive |
| 3 | End_3 | passive |
| MP | Frame | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/rotary-potentiometer-linear-10k-ohm.html)



SparkFun COM-09288 Features & Specs names exact ECC model. 2022 R0901N/R0902N p2 and p4 cover mechanical options. Earlier Panasonic EVUE/EVUF link does not identify this order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `potentiometer` |
| 3 | `rotary` |
| 4 | `9_mm` |
| 5 | `10000_ohm` |
| 6 | `linear` |
| 7 | `vertical` |
| 14 | `electronics_china` |
| 15 | `r0902n_dd1_b10k_gp` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp)



[Browse this category](../../navigation/electronic/potentiometer/rotary/9_mm/10000_ohm/linear/vertical/electronics_china/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).