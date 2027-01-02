# XKB U261-121N-4BS2S USB Type-C right-angle SMT plug, 12 contacts

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/usb_c/surface_mount/12_pin/right_angle_plug/xkb_connection/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9ODBPR`** or the three words **way beauty initial**.






## Drawing and model handoff

- **assembly** — Proposed alternate. Check tab reach, slot plating, board edge, shell straps and CC wiring before any substitution. Do not infer protocol support from contact count.
- **board evidence** — Adafruit 5978 breakout X1 and CC resistor fixer X2 match all 12 pin positions and 8.60 anchor pitch. X1 brings out superspeed and CC1 with shell floating. X2 leaves these five open and grounds shell. EAGLE milled slots 0.60 &#x00D7; 1.80 with pilot holes, signal lands 0.275 &#x00D7; 0.80 at stake centreline.
- **dimensions** — 8.75 &#x00D7; 13.61 overall, shell 8.25 &#x00D7; 2.40. Shell axis 0.95 above board. Display includes sprung features up to 1.60 above axis and 0.95 stake projection below seat.
- **land pattern** — Top layout p.1, origin at midpoint of stakes. 12 lands 0.30 &#x00D7; 1.00, 0.50 pitch, y &#x2212;0.15. Slots 0.45 &#x00D7; 1.80 on 8.60 centres. Board edge y +1.40. Approximate L-shaped shield copper by plated slot pads with adjacent same-net SMT rectangles. Check stencil and finished hole allowance.
- **marking** — XKB isometric, C2879827 underside and Adafruit 5978 reference have no fixed external print. Show stamped features only.
- **model reference** — Nickel finish shell and dark insert. Contact beams, rear tabs, openings and spring profiles simplified. Display only.
- **orientation** — Mouth toward bottom in PCB top view. Tails left to right A12 A7 A6 A5 B9 B10 B11 B12 A4 A3 A2 A1. Single CC1. Shield common.
- **package reference** — XKB 12-contact male Type-C plug. X-U261-121N-4BS2S A1, p.1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | XKB Connection |
| OOMP ID | `electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s` |
| Type | Connector |
| Package / style | usb c |
| Outline | 8.75 &#x00D7; 13.61 mm |
| Documented pins | 13 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance max milliohm | 40 |
| Durability cycles | 10000 |
| Insulation min megohm | 100 |
| Materials | Black housing, gold-plated copper alloy contacts, tin solder tails and stainless steel shell |
| Operating temperature | &#x2212;25 to +85 &#x00B0;C |
| Rated current a | 3 |
| Working voltage v | 5 |





## Engineering drawings


[![XKB U261-121N-4BS2S USB Type-C right-angle SMT plug, 12 contacts A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Above Board | 2.55 mm |
| Contact Count | 12 mm |
| Height | 3.5 mm |
| Length | 8.75 mm |
| Shell Height | 2.4 mm |
| Shell Width | 8.25 mm |
| Signal Pitch | 0.5 mm |
| Stake Length | 0.95 mm |
| Stake Pitch | 8.6 mm |
| Width | 13.61 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `U261-121N-4BS2S` |
| JLCPCB | [`C2879827`](https://jlcpcb.com/partdetail/C2879827) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | GND | passive |
| A12 | GND | passive |
| A2 | SSTXp1 | passive |
| A3 | SSTXn1 | passive |
| A4 | VBUS | passive |
| A5 | CC1 | passive |
| A6 | Dp1 | passive |
| A7 | Dn1 | passive |
| B10 | SSRXn1 | passive |
| B11 | SSRXp1 | passive |
| B12 | GND | passive |
| B9 | VBUS | passive |
| SH | Shield | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



XKB X-U261-121N-4BS2S A1 p.1, LCSC C2879827. Candidate for both Adafruit boards by net map and anchor pitch. Original vendor unknown.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `usb_c` |
| 4 | `surface_mount` |
| 5 | `12_pin` |
| 6 | `right_angle_plug` |
| 14 | `xkb_connection` |
| 15 | `u261_121n_4bs2s` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s)



[Browse this category](../../navigation/electronic/connector/usb_c/surface_mount/12_pin/right_angle_plug/xkb_connection/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).