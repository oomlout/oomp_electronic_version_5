# Samtec SSM-112-L-SV twelve-position SMT vertical socket, 2.54 mm pitch, selective gold

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/header/2_54_mm_pitch/surface_mount/single_row/12_pin/socket/samtec/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`849XXH`** or the three words **source one inmate**.






## Drawing and model handoff

- **assembly** — Check Photon mating depth, stacking height, pin 1 and paste over unused alternatives. Compare 1 &#x00D7; 2 mm legacy lands at &#x00B1;1.65 with the recommended lands. Inspect copper bridges on converted boards before substitution.
- **board evidence** — SparkFun Photon Wearable Shield guide shows two fitted female sockets. JP25 and JP26 have paired 1A/B to 12A/B lands at each position, same net per pair. With pin 1 left, use B for odds and A for evens. JP25 VIN to A0, JP26 3V3 to D0. CONN-12614 does not confirm manufacturer.
- **dimensions** — 30.48 &#x00D7; 2.54 mm body plan, 7.37 mm body height reference. 7.49 +0.05/&#x2212;0.12 mm to bend. 4.6 mm reference tail span in print. Top insertion 4.34&#x2013;7.24 mm without pass-through.
- **land pattern** — Footprint D fig. 3. Outside 5.11, inside 1.30 mm. Twelve alternating lands 1.02 &#x00D7; 1.905 mm. No LC holes. Stencil 0.152 mm per sheet 5.
- **marking** — DigiKey reference view shows no legible body legend. No permanent text specified in figure 1. Blank housing illustration, reverse face unverified.
- **model reference** — Black LCP, tin tails and recessed gold contacts. Select drawing reference 4.6 mm across tails. Entry recesses, base relief and spring shapes illustrative.
- **orientation** — Top view. Position 1 left, tail towards lower edge. Even tails towards upper edge. Keep pin 1 at source position 1.
- **package reference** — SSM single vertical, top entry, twelve sockets, L plating, no locking clips, polarizer or pickup pad.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Samtec |
| OOMP ID | `electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv` |
| Type | Connector |
| Package / style | header |
| Outline | 30.48 &#x00D7; 4.6 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current rating | 5.2 A per pin with TSW, 5.6 A per pin with TSM, two pins powered |
| Operating temperature | &#x2212;55 to +125 &#x00B0;C with gold contacts |
| Plating | 0.25 &#x00B5;m gold on phosphor bronze contact, matte tin on tail over nickel |
| Voltage rating | 405 V AC or 573 V DC family rating |





## Engineering drawings


[![Samtec SSM-112-L-SV twelve-position SMT vertical socket, 2.54 mm pitch, selective gold A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 7.37 mm |
| Body Width | 2.54 mm |
| Height | 7.49 mm |
| Length | 30.48 mm |
| Pitch | 2.54 mm |
| Width | 4.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SSM-112-L-SV` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Pin_1 | passive |
| 2 | Pin_2 | passive |
| 3 | Pin_3 | passive |
| 4 | Pin_4 | passive |
| 5 | Pin_5 | passive |
| 6 | Pin_6 | passive |
| 7 | Pin_7 | passive |
| 8 | Pin_8 | passive |
| 9 | Pin_9 | passive |
| 10 | Pin_10 | passive |
| 11 | Pin_11 | passive |
| 12 | Pin_12 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.samtec.com/products/ssm-112-l-sv)



Samtec SSM series print DG figure 1. Footprint D sheets 2 and 5, SSM catalogue and SSM family reference image from DigiKey reel listing 7858459. Local footprint and catalogue PDFs at queue/601_1100/evidence/639/. Exact order and board guide under evidence/745/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `header` |
| 4 | `2_54_mm_pitch` |
| 5 | `surface_mount` |
| 6 | `single_row` |
| 7 | `12_pin` |
| 8 | `socket` |
| 14 | `samtec` |
| 15 | `ssm_112_l_sv` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv)



[Browse this category](../../navigation/electronic/connector/header/2_54_mm_pitch/surface_mount/single_row/12_pin/socket/samtec/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).