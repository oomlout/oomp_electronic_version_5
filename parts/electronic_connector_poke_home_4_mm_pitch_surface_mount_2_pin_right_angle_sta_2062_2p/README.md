# STA 2062-2P two-position surface mount poke-home connector, 4 mm pitch

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/poke_home/4_mm_pitch/surface_mount/2_pin/right_angle/sta/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2MYZHW`** or the three words **drum top empower**.






## Drawing and model handoff

- **assembly** — Check release tool access and wire clearance, applicable voltage limit, and rear stencil dimensions. Never connect the four pads as separate circuits.
- **board evidence** — Rank 314 CONN-13512. Original Eagle description explicitly gives STA 2062-2P. All 26 sites agree on the two shared pairs after layer normalization.
- **dimensions** — 4 mm centres. 13.10 mm total, 12.70 mm moulding, 7.90 mm wide. Current STA drawing 4.50 mm high. Allow 4.60 mm for older drawing.
- **land pattern** — P. 2 lands 6 x 2 and 3.5 x 2 mm, 14 mm outer span. Separate 4 x 1.2 mm entry paste with 0.4 mm setback. Rear aperture 1.8 x 1.2 mm at X=5.6 estimated from drawing, rectangular approximation. Verify stencil before fab.
- **marking** — 2062 appears on the older drawing only. Current STA family photo does not establish a fixed inscription. Leave lettering unresolved.
- **model reference** — Two-position derivative of STA family drawing. PPA tone based on family photo. Port shape, internal springs, tabs and release recess details illustrative.
- **orientation** — Wire entry on negative X. Upper pair 1 (P1 and P3), lower pair 2 (P2 and P4) by board convention.
- **package reference** — Two independent spring clamps with release buttons. Four surface lands. No retaining posts.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STA |
| OOMP ID | `electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p` |
| Type | Connector |
| Package / style | poke home |
| Outline | 13.1 &#x00D7; 7.9 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 9 A |
| Material | PPA GF UL94 V-0, tin plated copper alloy contacts |
| Temperature | -60 to +105 C |
| Voltage | STA 2062 family p. 1 gives 320 V UL and 160 V IEC. SparkFun drawing states 250 V. Confirm approval for intended application. |
| Wire | 24 to 18 AWG solid, IEC 0.2 to 0.75 mm2, strip 7 to 9 mm |





## Engineering drawings


[![STA 2062-2P two-position surface mount poke-home connector, 4 mm pitch A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length | 12.7 mm |
| Height | 4.5 mm |
| Lead Pitch | 4.0 mm |
| Length | 13.1 mm |
| Width | 7.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `2062-2P` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | 1 | passive |
| 2 | 2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.cn-sta.com/index.php?s=/Mobile/Show/index/cid/743/id/1771.html)



STA 2062 PDF p. 1 ratings and p. 2 family outline, pattern, 2062-2P ordering. Two-pole width independently checked against SparkFun drawing https://cdn.sparkfun.com/assets/d/e/8/5/4/HTB1Y3tTSXXXXXb4XVXXq6xXFXXXB.jpg via https://www.sparkfun.com/poke-home-connector-2-pin.html





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `poke_home` |
| 4 | `4_mm_pitch` |
| 5 | `surface_mount` |
| 6 | `2_pin` |
| 7 | `right_angle` |
| 14 | `sta` |
| 15 | `2062_2p` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p)



[Browse this category](../../navigation/electronic/connector/poke_home/4_mm_pitch/surface_mount/2_pin/right_angle/sta/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).