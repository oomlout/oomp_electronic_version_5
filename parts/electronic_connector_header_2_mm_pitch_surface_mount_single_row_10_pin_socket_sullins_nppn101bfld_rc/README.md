# Sullins 2 mm pitch 10-way single-row surface-mount socket, gold flash

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/header/2_mm_pitch/surface_mount/single_row/10_pin/socket/sullins/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1YFY6N`** or the three words **cram cradle plate**.






## Drawing and model handoff

- **board evidence** — Rank 33. Nine XBEE-1B3 footprints, two sockets each on 22 mm centres. Map contacts 1&#x2013;10 and 11&#x2013;20 with second socket rotated 180&#x00B0;. Arduino Fio is on the reverse. Legacy pads 1.70 &#x00D7; 0.85 at &#x00B1;1.50 differ from drawing. Check toe solder and radio keepout. CONN-09042 on four boards does not identify the order. This is a socket candidate only, never an alias for a radio or pair.
- **dimensions** — 20.50 &#x00B1;0.35 &#x00D7; 2.40 mm insulator, height 4.60 &#x00B1;0.25 mm, overall lead span 4.00 &#x00B1;0.30 mm.
- **land pattern** — KiCad Pin1Left in vertical orientation matches drawing D rotated clockwise. 2.0 &#x00D7; 0.9 mm pads at &#x00B1;1.60 mm with 5.20 mm outside span.
- **marking** — No printed legend on the visible surfaces of the DigiKey order photograph https://mm.digikey.com/Volume0/opasdata/d220001/derivates/1/001/143/254/NPPN101BFLD-RC_sml%28200x200%29.jpg or the SparkFun 10030-04.jpg socket. Do not print the SKU or a pin index.
- **model reference** — Drawing 10489 outer dimensions, 10 openings and gold contacts. Throats, spring form and transition under housing illustrative. Generic library STEP differs in length, height and span.
- **orientation** — Drawing style D has contact 1 at bottom left in the horizontal plan. Rotate clockwise to match KiCad pad 1 at upper left.
- **package reference** — One black nylon 6T socket with ten alternating SMT tails. Wave or manual soldering per N material option. Do not assume the LCP thermal profile.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Sullins |
| OOMP ID | `electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc` |
| Type | Connector |
| Package / style | header |
| Outline | 20.5 &#x00D7; 4.0 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact | Gold flash over nickel on phosphor bronze. 20 m&#x03A9; maximum contact resistance. Accepts 0.50 mm square posts. |
| Current | 2 A per drawing 10489 and DigiKey |
| Temperature | &#x2212;40 to +105 &#x00B0;C |
| Voltage | 150 V AC/DC |





## Engineering drawings


[![Sullins 2 mm pitch 10-way single-row surface-mount socket, gold flash A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Buy two sockets per XBee module. SparkFun PRT-10030 supplies the drawing but does not specify all Sullins suffixes. Order NPPN101BFLD-RC for the stated style and finish.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 4.6 mm |
| Insulator Width | 2.4 mm |
| Lead Thickness | 0.2 mm |
| Lead Width | 0.5 mm |
| Length | 20.5 mm |
| Pitch | 2.0 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NPPN101BFLD-RC` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Contact 1 | passive |
| 2 | Contact 2 | passive |
| 3 | Contact 3 | passive |
| 4 | Contact 4 | passive |
| 5 | Contact 5 | passive |
| 6 | Contact 6 | passive |
| 7 | Contact 7 | passive |
| 8 | Contact 8 | passive |
| 9 | Contact 9 | passive |
| 10 | Contact 10 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/2mm-10pin-xbee-socket-smd.html)



Sullins 10489 Rev F, p. 1. NPPN101BFLD-RC, 10 contacts, style D. Exact order verified at https://www.digikey.co.uk/en/products/detail/sullins-connector-solutions/NPPN101BFLD-RC/810025. The older family sheet https://cdn.sparkfun.com/assets/a/0/2/5/a/xbee-socket-datasheet-PRT-10030.pdf lists 1 A and 20 mm. Use the order drawing for this specific socket.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `header` |
| 4 | `2_mm_pitch` |
| 5 | `surface_mount` |
| 6 | `single_row` |
| 7 | `10_pin` |
| 8 | `socket` |
| 14 | `sullins` |
| 15 | `nppn101bfld_rc` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc.kicad_mod) |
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
| **Pinsocket 1x10 p2.00mm vertical smd pin1left** | — | [STEP](data/kicad_models/Connector_PinSocket_2.00mm.3dshapes/PinSocket_1x10_P2.00mm_Vertical_SMD_Pin1Left.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_header_2_mm_pitch_surface_mount_single_row_10_pin_socket_sullins_nppn101bfld_rc)



[Browse this category](../../navigation/electronic/connector/header/2_mm_pitch/surface_mount/single_row/10_pin/socket/sullins/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).