# Molex 104224-0820 push-pull nano-SIM socket, six contacts, 1.11 mm height

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/nano_sim/surface_mount/6_pin/molex/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1D7WAV`** or the three words **cart fade pitch**.






## Drawing and model handoff

- **assembly** — Keep rear anchors free of signal and ground. Front face extends 0.10 &#x00B1;0.05 beyond board outline per p1. Preserve card access, check mask and routing before substitution.
- **board evidence** — SparkFun nRF9160 Thing Plus J6 MR90 underside CONN-15682 gives exact Molex 104224-0820. All twelve EAGLE lands agree. S1&#x2013;S6 SIM_VCC, SIM_RST, SIM_CLK, GND, VPP, SIM_IO. G1&#x2013;G4 GND, R1/R2 isolated.
- **dimensions** — Shell 9.75 &#x00D7; 12.30, 1.11 high. Include two 0.30 side projections and 0.25 rear projection. Contact pitch 2.54, tail pitch 1.20.
- **land pattern** — P1 all 12 lands. Four grounded G tabs, rear two isolated anchors. Conservative front copper exclusion spans all six no-pattern windows at X 0 and &#x00B1;2.54. Keep solder resist over contact area.
- **marking** — P1 top view moulded or stamped lowercase molex at rear right. Reproduce text only. S and G references are drawing callouts.
- **model reference** — P1 and DigiKey 7785572 photo.jpg. Nickel cover, natural insulator and gold springs. Slot profiles, contact curvature, shell folds and text font illustrative.
- **orientation** — Component side, insertion at bottom. Front to rear on right S1 S2 S4, on left S3 S5 S6. SIM C1 C2 C3 C5 C6 C7 map to S1&#x2013;S6.
- **package reference** — SD-104224-001 p1, 104224-0820. PS-104224-001 p1 confirms push-pull format.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Molex |
| OOMP ID | `electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820` |
| Type | Connector |
| Package / style | nano sim |
| Outline | 10.35 &#x00D7; 12.55 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Card detect | No |
| Contact material | Copper alloy, gold over palladium on nickel, gold tails |
| Contact resistance max milliohm | 100 |
| Contacts | 6 |
| Current max a | 0.5 |
| Housing | Natural high temperature thermoplastic UL94V-0 |
| Insulation resistance min megohm | 1000 |
| Shell | Nickel plated stainless steel |
| Temperature c | &#x2212;25 to +85 |
| Voltage max v | 10 |





## Engineering drawings


[![Molex 104224-0820 push-pull nano-SIM socket, six contacts, 1.11 mm height A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Card Contact Pitch | 2.54 mm |
| Height | 1.11 mm |
| Length | 10.35 mm |
| Rear Tab Pitch | 3.64 mm |
| Shell Length | 12.3 mm |
| Shell Width | 9.75 mm |
| Tail Pitch | 1.2 mm |
| Width | 12.55 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `104224-0820` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| G1 | SHIELD | passive |
| G2 | SHIELD | passive |
| G3 | SHIELD | passive |
| G4 | SHIELD | passive |
| S1 | VCC | passive |
| S2 | RST | passive |
| S3 | CLK | passive |
| S4 | GND | passive |
| S5 | VPP | passive |
| S6 | IO | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.molex.com/en-us/products/part-detail/1042240820)



Molex SD-104224-001 p1 order 104224-0820, no switch. Ratings from PS-104224-001 pp1&#x2013;2 in queue/601_1100/evidence/788/specification.pdf.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `nano_sim` |
| 4 | `surface_mount` |
| 5 | `6_pin` |
| 14 | `molex` |
| 15 | `104224_0820` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820)



[Browse this category](../../navigation/electronic/connector/nano_sim/surface_mount/6_pin/molex/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).