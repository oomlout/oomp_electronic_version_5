# MUP-C7801-2 push-push nano-SIM socket, normally closed detect, no posts

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/nano_sim/surface_mount/6_pin/push_push_card_detect/mup/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4A2SZG`** or the three words **horror machine wealth**.






## Drawing and model handoff

- **assembly** — Alternate only. Verify no-post assembly retention, solder overlap on 0.65 &#x00D7; 1.23 legacy pads, shell ground, NC sense, copper and via exclusions and card stroke. Legacy six restrict areas differ from p8. Do not infer -2 from CONN-16272.
- **board evidence** — SparkFun SARA-R5 J9 and RTK EVK J2 both name ATOM-A03621 or MUP-C7801 in NANO_SIM_PP. Contacts align within 0.005 mm in X. C6 unused on both. J9 grounds shell and routes SIM_DET. J2 leaves shell and detect open. Two legacy locator drills unused by -2.
- **dimensions** — 13 mm across anchors, 12.20 mm shell, 13.50 mm deep plus 0.95 terminal projection, height 1.35 &#x00B1;0.10 mm. Card projects 1.20 working, 4.10 ejected and 0.30 fully pressed.
- **land pattern** — Page 8 top view. Six 0.75 &#x00D7; 1.13 lands on 1.27 pitch plus 0.65 &#x00D7; 1.13 CD at 0.95 from C5. Shell tabs 0.58 &#x00D7; 2.10 on 13 &#x00D7; 12 centres. Conservative rectangle covers all seven no-pattern and no-via regions.
- **marking** — MUP logo shown in drawing but absent on Minyx A8371 top photo. Leave lid blank pending exact lot confirmation.
- **model reference** — Drawing page 8 and photographs. Model empty socket, five inspection holes and stamped reliefs. Side clips, ejector and contacts illustrative. Keep lid spring area free.
- **orientation** — Component view, card enters from bottom. Rear left to right C3 C7 C2 C6 C1 C5 CD. Four shell GND tabs mapped to SH. No C4/C8.
- **package reference** — MUP-C7801-2, black thermoplastic, stainless shell and spring, phosphor bronze contacts, no posts. Exclude push-pull and hinged styles.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | MUP Industrial |
| OOMP ID | `electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2` |
| Type | Connector |
| Package / style | nano sim |
| Outline | 13.0 &#x00D7; 14.45 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance | 150 m&#x03A9; max data, 500 m&#x03A9; max switch |
| Detect | Normally closed CD to ground, opens when inserted |
| Durability cycles min | 1500 |
| Interface | Nano SIM 12.30 &#x00D7; 8.80 &#x00D7; 0.67 mm, six contacts, push-push |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Rating | 10 &#x00B5;A to 1 A, 50 V max connector rating only. Observe card supply limits. |





## Engineering drawings


[![MUP-C7801-2 push-push nano-SIM socket, normally closed detect, no posts A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 13.5 mm |
| Height | 1.35 mm |
| Length | 13.0 mm |
| Pitch | 1.27 mm |
| Shell Width | 12.2 mm |
| Terminal Projection | 0.95 mm |
| Width | 14.45 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MUP-C7801-2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| C1 | VCC | passive |
| C2 | RST | passive |
| C3 | CLK | passive |
| C5 | GND | passive |
| C6 | VPP | passive |
| C7 | I/O | passive |
| CD | Detect_NC | passive |
| SH | Shield_GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.minyx.eu/drzak-pro-nanosim-kartu-push-push-6-1pin-c7801-2-bez-pozicovych-pinu)



MUP-C7801-2 sample approval rev 1.1 dated May 31 2021 pp. 4&#x2013;6, 8 via Minyx. Two A8371 photos saved at queue/601_1100/evidence/672/. Candidate from MUP-C7801 family named in SparkFun package.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `nano_sim` |
| 4 | `surface_mount` |
| 5 | `6_pin` |
| 6 | `push_push_card_detect` |
| 14 | `mup` |
| 15 | `mup_c7801_2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2)



[Browse this category](../../navigation/electronic/connector/nano_sim/surface_mount/6_pin/push_push_card_detect/mup/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).