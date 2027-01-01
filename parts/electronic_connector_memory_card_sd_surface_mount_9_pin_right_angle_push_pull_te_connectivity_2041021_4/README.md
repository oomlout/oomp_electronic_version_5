# TE Connectivity 2041021-4 full-size SD push-pull top-mount socket with locating posts

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/memory_card/sd/surface_mount/9_pin/right_angle/push_pull/te_connectivity/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3SNALA`** or the three words **genuine disorder foam**.






## Drawing and model handoff

- **assembly** — Candidate only. Hold pending post fit (board pitch 21.10 mm), tab overlap in both layout variants, shell commoning, switch operation and slot clearance. Original order unknown.
- **board evidence** — Rank 079. All three SDMMC06132 layouts use SPI on 1,2,5,7 with grounds on 3 and 6, 3V3 on 4, unused 8/9, CD on 10, WP on 11. Check switch polarity. GP and GP3 grounded, GP2 and GP4 unconnected. See evidence/079/README.md.
- **dimensions** — Body 26.60 &#x00D7; 25.00 mm per TE. Height 3.30 mm based on DigiKey listing index. Model envelope includes estimated tabs and 1.0 mm posts below PCB.
- **land pattern** — Use KiCad 2041021 footprint. Locator drills 1.10 and 1.60 mm on 21.00 mm centres. Four SH tabs and eleven signal lands. Check actual TE drawing and clear insertion path.
- **marking** — Family photographs on p. 1 include variable inscriptions. Page 2 identifies order only. No verified fixed shell legend, leave blank.
- **model reference** — KiCad SD_TE_2041021 F.Fab outline and TE guide. Shell cutouts, post sizes, insulator, internal switches and contacts simplified for display. See evidence/079/README.md.
- **orientation** — Signal row at rear. Pin 1 right of centre when viewed from above with slot towards viewer. Pin 9 at far right.
- **package reference** — TE 2041021 standard SD, 9 card contacts plus detect, write-protect and common shell. No microSD or push-push mechanism.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | TE Connectivity |
| OOMP ID | `electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4` |
| Type | Connector |
| Package / style | memory card |
| Outline | 28.2 &#x00D7; 26 mm |
| Documented pins | 12 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Supply | Board uses 3.3 V. Confirm current and voltage limits from TE before release. |
| Temperature | -25 to +85 &#x00B0;C per JLC C593038 |





## Engineering drawings


[![TE Connectivity 2041021-4 full-size SD push-pull top-mount socket with locating posts A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 25 mm |
| Body Width | 26.6 mm |
| Height | 4.3 mm |
| Height Above Board | 3.3 mm |
| Length | 28.2 mm |
| Width | 26 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `2041021-4` |
| JLCPCB | [`C593038`](https://jlcpcb.com/partdetail/C593038) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CD/DAT3 | passive |
| 2 | CMD | passive |
| 3 | VSS | passive |
| 4 | VDD | passive |
| 5 | CLK | passive |
| 6 | VSS | passive |
| 7 | DAT0 | passive |
| 8 | DAT1 | passive |
| 9 | DAT2 | passive |
| 10 | CARD_DETECT | passive |
| 11 | WRITE_PROTECT | passive |
| SH | SHELL | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TE Quick Reference Guide for SD Memory Cards, p. 2. 2041021-4, standard top mount push/pull with posts, 10 Au, tape and reel. KiCad cites customer drawing 2041021 B. Obtain current print and ratings before fabrication.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `memory_card` |
| 4 | `sd` |
| 5 | `surface_mount` |
| 6 | `9_pin` |
| 7 | `right_angle` |
| 8 | `push_pull` |
| 14 | `te_connectivity` |
| 15 | `2041021_4` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4)



[Browse this category](../../navigation/electronic/connector/memory_card/sd/surface_mount/9_pin/right_angle/push_pull/te_connectivity/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).