# Hirose ZX80-B-5SA(30) vertical Micro-B USB plug with mounting flange

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/micro_usb/surface_mount/5_pin/vertical/plug/hirose/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1O9CTJ`** or the three words **cliff cream kind**.






## Drawing and model handoff

- **assembly** — Candidate only. Check suffix and mounting hardware. Rework shell holes and confirm plated slot support before substitution. Original P$6&#x2013;9 are floating. Check continuity to shell, ground policy and plug alignment.
- **board evidence** — SparkFun USB Micro-B Plug Breakout JP2 R180 CONN-09900. EAGLE cites ZX80-B-5SA with unproven flag. VCC, D&#x2212;, D+, ID and GND match pins 1&#x2013;5. Same SMT lands and flange centres. Original &#x00D8;3.30 mounting holes and &#x00D8;1.016 round P$6&#x2013;9 drills around X &#x00B1;3.11 differ from drawing.
- **dimensions** — Overall flange 20.55 &#x00D7; 6.30. Mating end 13.0 above datum plus tabs 1.15 below. Neck 8.55 wide and shell projects 5.9 above neck.
- **land pattern** — P1 recommended pattern, Y down from mating centre. Five 0.40 &#x00D7; 2.20 lands at Y1.80, pitch 0.65. SH columns X &#x00B1;3.325 with 0.50 &#x00D7; 1.30 slots at Y&#x2212;1.29 and 0.50 &#x00D7; 1.60 at Y1.86. Two &#x00D8;2.20 NPTH at X &#x00B1;8.275 Y&#x2212;0.37.
- **marking** — Hirose p1 HRS and variable cavity mark face the board. No visible fixed legend on the exposed faces of SparkFun BOB-10031 photo 10031-01a. Omit hidden tooling marks.
- **model reference** — Hirose p1 and SparkFun assembly photo. Approximate flange ribs, shell seams, retention springs, contact bends and tongue. Hirose product image is a family montage.
- **orientation** — Top view looking into plug, contacts along lower edge. Pin 1 left and 5 right. Mating axis normal to PCB. Keep SH distinct from GND.
- **package reference** — Hirose drawing EDC-126145-30-00 p1, vertical cradle plug, flange, five SMT contacts and four plated through slots. Tray version (30).


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Hirose Electric |
| OOMP ID | `electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30` |
| Type | Connector |
| Package / style | micro usb |
| Outline | 20.55 &#x00D7; 6.3 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | USB 2.0 Micro-B plug |
| Mating cycles | 10000 |
| Operating temperature c | -30 to +85 |
| Power mode | 1.8 A per pin 1 and 5, 0.5 A per pin 2 through 4 |
| Rated voltage vac | 30 |
| Signal only | 1 A per pin |





## Engineering drawings


[![Hirose ZX80-B-5SA(30) vertical Micro-B USB plug with mounting flange A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Contact Pitch | 0.65 mm |
| Flange Radius | 1.6 mm |
| Height | 14.15 mm |
| Height Above Pcb | 13.0 mm |
| Length | 20.55 mm |
| Mounting Hole Spacing | 16.55 mm |
| Tab Projection | 1.15 mm |
| Width | 6.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ZX80-B-5SA(30)` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VBUS | power_out |
| 2 | D- | bidirectional |
| 3 | D+ | bidirectional |
| 4 | ID | passive |
| 5 | GND | power_out |
| SH | Shield | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/hirose-electric-co-ltd/ZX80-B-5SA-30/5994709)



Hirose CL0242-0019-7-30. Specification ELC-126145-30-00 p1 gives ratings. Companion drawing EDC-126145-30-00 pp1&#x2013;2 gives dimensions, footprint and plating. https://www.hirose.com/api/v1/products/CL0242-0019-7-30/documents/drawing_2d/content?lang=EN





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `micro_usb` |
| 4 | `surface_mount` |
| 5 | `5_pin` |
| 6 | `vertical` |
| 7 | `plug` |
| 14 | `hirose` |
| 15 | `zx80_b_5sa_30` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30)



[Browse this category](../../navigation/electronic/connector/micro_usb/surface_mount/5_pin/vertical/plug/hirose/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).