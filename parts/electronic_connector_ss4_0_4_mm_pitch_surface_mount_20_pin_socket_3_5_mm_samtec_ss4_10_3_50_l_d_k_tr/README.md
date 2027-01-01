# Samtec SS4-10-3.50-L-D-K-TR 20-contact 0.4 mm vertical SMT socket, 3.50 lead style

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/ss4/0_4_mm_pitch/surface_mount/20_pin/socket/3_5_mm/samtec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3SH2KV`** or the three words **gentle drop diagram**.






## Drawing and model handoff

- **assembly** — Socket only. Remove K film before mating. A 6 mm stack requires ST4 2.50 per SX4 table 1. Verify fitted modem header, wipe, mounting hardware and transmit peak current before assembly.
- **board evidence** — SparkFun Artemis Global Tracker J1 CONN-14689 EAGLE describes this exact socket under IRIDIUM_9603N. Pins 1/2 EXT_PWR, 3/4 GND, 5 enable, 6/7 UART, 12 ring, 19 availability. Standoffs J8 and J9 are M2 &#x00D7; 6 mm, 25 mm apart, 25.6 mm behind J1.
- **dimensions** — Reference envelope 7.54 &#x00D7; 5 &#x00D7; 4.00, central body 5.46 &#x00D7; 4.35. Contact span 3.60, pitch 0.40. Height to contact feature 3.35 &#x00B1;0.08. Film &#x00D8;3.50.
- **land pattern** — Samtec footprint sheet 1, 20 pads 0.23 &#x00D7; 0.93, outer span 5.60. Official KiCad pin 1 at &#x2212;1.80,+2.335. No PA holes. Source board uses 0.23 &#x00D7; 1.20 at &#x00B1;2.435, same pitch and numbering rotated 180&#x00B0;.
- **marking** — No text shown on Samtec K film illustration. Show plain amber film before removal.
- **model reference** — Drawing approximation in KiCad orientation. Use black moulding per material callout, simplify spring curves, reliefs and key. No mating header, module or mounting hardware included.
- **orientation** — Pin 1 upper right in Samtec top view with projecting key on right. Rotate 180&#x00B0; to KiCad, odd row below, 1 lower left and 2 upper left.
- **package reference** — Samtec SS4-XX-X.XX-X-D-X-XX-XR, table 1 row 10, fig. 2 for 3.50 lead style and fig. 4 for K pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Samtec |
| OOMP ID | `electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr` |
| Type | Connector |
| Package / style | ss4 |
| Outline | 7.54 &#x00D7; 5.0 mm |
| Documented pins | 20 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Housing | Black LCP UL94 V-0 per print. Listing illustration appears grey. |
| Mating | ST4 styles 1.00, 1.50 and 2.50 give nominal stacks 4.5, 5 and 6 mm respectively. |
| Plating | 10 &#x00B5;in selective gold over contact area, matte tin on tails. Phosphor bronze contacts. |
| Ratings | Listing max 1.6 A, 155 VAC or 219 VDC. Rev H p.2 specifies 1.4 A with one contact powered per row at 4 mm stack, &#x2212;55 to +125 &#x00B0;C. Confirm derating for actual stack, simultaneous loading and temperature. |





## Engineering drawings


[![Samtec SS4-10-3.50-L-D-K-TR 20-contact 0.4 mm vertical SMT socket, 3.50 lead style A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 4.35 mm |
| Contact Pitch | 0.4 mm |
| Contact Span | 3.6 mm |
| Height | 4.0 mm |
| Land Row Spacing | 4.67 mm |
| Lead Width | 0.15 mm |
| Length | 7.54 mm |
| Placement Disc Diameter | 3.5 mm |
| Positions Per Row | 10 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SS4-10-3.50-L-D-K-TR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1 | passive |
| 2 | 2 | passive |
| 3 | 3 | passive |
| 4 | 4 | passive |
| 5 | 5 | passive |
| 6 | 6 | passive |
| 7 | 7 | passive |
| 8 | 8 | passive |
| 9 | 9 | passive |
| 10 | 10 | passive |
| 11 | 11 | passive |
| 12 | 12 | passive |
| 13 | 13 | passive |
| 14 | 14 | passive |
| 15 | 15 | passive |
| 16 | 16 | passive |
| 17 | 17 | passive |
| 18 | 18 | passive |
| 19 | 19 | passive |
| 20 | 20 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.samtec.com/products/ss4-10-3.50-l-d-k-tr)



Samtec revision S sheets 1&#x2013;3. Lead style 3.50 and K film, no latch or alignment pins. See footprint rev K, SX4 mated views rev B and SS4/ST4 spec H in queue/601_1100/evidence/792.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `ss4` |
| 4 | `0_4_mm_pitch` |
| 5 | `surface_mount` |
| 6 | `20_pin` |
| 7 | `socket` |
| 8 | `3_5_mm` |
| 14 | `samtec` |
| 15 | `ss4_10_3_50_l_d_k_tr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr)



[Browse this category](../../navigation/electronic/connector/ss4/0_4_mm_pitch/surface_mount/20_pin/socket/3_5_mm/samtec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).