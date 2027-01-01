# 4UCON 19269 switched 3.5 mm stereo jack, right-angle SMT with two locating posts

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/audio_jack/3_5_mm/trs/dual_switch/right_angle/surface_mount/4ucon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8E54FP`** or the three words **strike slice super**.






## Drawing and model handoff

- **assembly** — Check board thickness, edge clearance, paste and switch nets before substitution. Translate numbered lands to KiCad S/T/R/TN/RN in order.
- **board evidence** — Five Adafruit 4UCONN_19269 sites match hole and switch layout. MAX9744 leaves 4/5 open. Voice Bonnet ties both shunts like SI4713 and the two UDA1334 boards, and extends pads 1/2/3/5. Historical pad 1 X 2.50 versus 2.40 and pad 4 X 15.80 versus 15.75.
- **dimensions** — 17 from nose to rear of housing plus 2 mm tail. Front overhang 2.5, housing 6 wide and 5 high. &#x00D8;1.5 posts extend 0.8 below seating plane. Overall width 8.2.
- **land pattern** — Top view from front housing plane, Y positive down. &#x00D8;2 NPTH at X 3.5 and 10.5. Y &#x00B1;3.45 derived from 2.2 inner edges. Pad 4 ends at X 17. Recommended board t=1.2 mm.
- **marking** — No fixed legend specified in B2. Omit text. Drawing callouts and logo are not body markings.
- **model reference** — B2 sheet 1. Body, bore, posts and contact exits from views. Lip diameter, contact forming and recesses illustrative.
- **orientation** — Top view, mouth at left. Sleeve S=1, tip T=2, ring R=3. Normally closed shunts TN=4 to 2 and RN=5 to 3 open with plug inserted.
- **package reference** — Black PA10T UL94V-0 with plastic bushing and silver-plated contacts. 3.5 mm three-pole plug. Series 1811, 800 per reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | 4UCON |
| OOMP ID | `electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269` |
| Type | Connector |
| Package / style | audio jack |
| Outline | 19 &#x00D7; 8.2 mm |
| Documented pins | 5 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance | 50 m&#x03A9; maximum initially, 100 m&#x03A9; maximum after test |
| Current rating a | 0.5 |
| Insulation | 100 M&#x03A9; minimum at 500 V DC initially |
| Life cycles min | 5000 |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Voltage rating | 30 V DC |





## Engineering drawings


[![4UCON 19269 switched 3.5 mm stereo jack, right-angle SMT with two locating posts A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Axis Height | 2.5 mm |
| Body Height | 5 mm |
| Body Length | 14.5 mm |
| Body Width | 6 mm |
| Bore Diameter | 3.6 mm |
| Bushing Length | 2.5 mm |
| Height | 5.8 mm |
| Length | 19 mm |
| Pcb Hole Diameter | 2 mm |
| Peg Depth | 0.8 mm |
| Peg Diameter | 1.5 mm |
| Peg Spacing | 7 mm |
| Width | 8.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `19269` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| R | Ring_3 | passive |
| RN | Ring_NC_5 | passive |
| S | Sleeve_1 | passive |
| T | Tip_2 | passive |
| TN | Tip_NC_4 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](http://www.4uconnector.com/online/SearchPro.asp?FormName=ProSearch&FormAction=search&s_GroupNo=&sample=0&s_keyword=19269)



4UCON series 1811, 19269 B2, 439NG26801, 2023-07-26 sheet 1. Select the leftmost schematic with both shunts. The other three schematics omit at least one shunt.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `audio_jack` |
| 4 | `3_5_mm` |
| 5 | `trs` |
| 6 | `dual_switch` |
| 7 | `right_angle` |
| 8 | `surface_mount` |
| 14 | `4ucon` |
| 15 | `19269` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269)



[Browse this category](../../navigation/electronic/connector/audio_jack/3_5_mm/trs/dual_switch/right_angle/surface_mount/4ucon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).