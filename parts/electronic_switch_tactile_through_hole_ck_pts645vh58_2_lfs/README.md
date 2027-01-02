# C&K PTS645VH58-2 LFS right-angle through-hole tactile switch, 2 N

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/tactile/through_hole/ck/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6WVS2J`** or the three words **raise jacket oxygen**.






## Drawing and model handoff

- **assembly** — Hold fit. Rotate stock 180&#x00B0; to face board edge, swapping equivalent NO terminals. Legacy tip 6.25 from signal row vs 5.8 nominal. Check panel reach, travel, force, height and tab drill clearance. Do not force into &#x00D8;1.2 holes.
- **board evidence** — RTK EVK and Reference Station BOOT and RESET close GND to N$29 and N$28 via normally closed jumpers to ESP0/BOOT and RESET respectively. Legacy 1/2 at 4.5 pitch, M1/M2 unconnected on 7 pitch and 2.5 offset with &#x00D8;1.20 holes.
- **dimensions** — THT p. 3 shows 3.9 actuator example. Substitute option 58 from p. 4, 5.8 nominal (DigiKey 5.85). Rear reach 4.2. Axis 4.05, face 6.2, overall illustrative 7.15 above PCB. Tabs to 3.95 below and 8.5 across.
- **land pattern** — C&K &#x00D8;1 holes on 4.5 pitch and &#x00D8;1.3 holes on 7 pitch 2.55 behind. KiCad &#x00D8;0.99 and &#x00D8;1.30 with 7.01 tab pitch and 2.49 row offset. Review 0.06 offset versus &#x00B1;0.05 recommendation.
- **marking** — DigiKey 1146783 photo shows a dark round plunger and plain metal face, no readable text. Leave unseen surfaces blank in illustration.
- **model reference** — Drawing pp. 3&#x2013;4 and photo. Show 5.8 option with formed retaining clips, bracket and four stakes. Face thickness, edge radii, stem taper and hidden details approximate. Envelope includes tabs.
- **orientation** — Looking into actuator, pin 1 left and 2 right. Plunger faces KiCad &#x2212;Y in stock footprint, opposite the source. Tabs are mechanical only.
- **package reference** — PTS645V H 58 -2 LFS through hole, silver plated. SparkFun SWCH-13896 is an internal code. C&K is an alternative for evaluation.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | C&K |
| OOMP ID | `electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs` |
| Type | Switch |
| Package / style | tactile |
| Outline | 8.5 &#x00D7; 10.0 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bounce time max ms | 5 |
| Contact form | SPST normally open, momentary |
| Operating force n | 2.0 |
| Rated load | 50 mA at 12 V DC maximum |





## Engineering drawings


[![C&K PTS645VH58-2 LFS right-angle through-hole tactile switch, 2 N A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Above Board Height | 7.15 mm |
| Actuator Diameter | 3.5 mm |
| Actuator Length | 5.8 mm |
| Axis Height | 4.05 mm |
| Below Board Length | 3.95 mm |
| Body Width | 7.5 mm |
| Height | 11.1 mm |
| Lead Pitch | 4.5 mm |
| Length | 8.5 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PTS645VH58-2 LFS` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Contact A | passive |
| 2 | Contact B | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/littelfuse-c-k/PTS645VH58-2-LFS/1146783)



Littelfuse C&K PTS645V series rev MI 08/18/26 pp. 1, 3&#x2013;4. DigiKey 1146783 listing and photo in queue/601_1100/evidence/661/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `tactile` |
| 4 | `through_hole` |
| 14 | `ck` |
| 15 | `pts645vh58_2_lfs` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs.kicad_mod) |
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
| **Sw tactile spst angled pts645vx58-2lfs** | — | [STEP](data/kicad_models/Button_Switch_THT.3dshapes/SW_Tactile_SPST_Angled_PTS645Vx58-2LFS.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs)



[Browse this category](../../navigation/electronic/switch/tactile/through_hole/ck/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).