# C&K KMR231NGLFS 3 N tactile switch, 1.9 mm high

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/tactile/surface_mount/ck/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2HXMHD`** or the three words **divorce critic gain**.






## Drawing and model handoff

- **assembly** — Candidate only. Hold 2.5 mm sites for actuator height and clearance review. Confirm actual order, force and current per board, particularly low-current reset inputs. Check paired lands and unconnected duplicate pads.
- **board evidence** — 74 sites agree on pad geometry and horizontal pairs. Of 61 EAGLE sites, 28 SWCH-13065 include libraries linking KMR231NG LFS as an example, 33 SWCH-15606 cite the family. A further 13 native KiCad sites specify 2.5 mm height. No blanket mapping. C&K RKB2 is 3.2 mm wide and KMR221 has different force.
- **dimensions** — Body 4.2 &#x00D7; 2.8 mm, 4.6 terminal span. Overall height 1.9 &#x00B1;0.2 mm.
- **land pattern** — Page 2 NG layout. Four 0.9 &#x00D7; 1.0 mm lands on 4.1 &#x00D7; 1.6 mm centres, no ground pad. Matches KiCad.
- **marking** — No fixed text on p. 2 NG drawing or visible on the upper face in LCSC C221679 photo. Use blank actuator and cover. Underside unverified.
- **model reference** — KiCad KMR2 model without ground pin, matching terminal span, width and height. Dark actuator and metallic top cover as in C221679. Finish illustrative.
- **orientation** — Top view. C&K pins 4 and 1 are upper common, 3 and 2 lower common. KiCad repeats 1 above and 2 below. Map by position, not individual pad number.
- **package reference** — C&K KMR231 NG LFS, non-grounded, standard current. Distinct from the 2 N KMR221 and ULC variants.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | C&K |
| OOMP ID | `electronic_switch_tactile_surface_mount_ck_kmr231nglfs` |
| Type | Switch |
| Package / style | tactile |
| Outline | 4.2 &#x00D7; 2.8 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact form | SPST momentary normally open |
| Mechanical life | 150,000 cycles |
| Operating force | 3.0 &#x00B1;0.75 N |
| Operating temperature | &#x2212;40 to 85 &#x00B0;C |
| Rated current | 1&#x2013;50 mA standard silver |
| Rated power | 1 VA maximum |
| Rated voltage | 32 V DC maximum |
| Travel | 0.25 &#x00B1;0.1 mm |





## Engineering drawings


[![C&K KMR231NGLFS 3 N tactile switch, 1.9 mm high A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.9 mm |
| Length | 4.2 mm |
| Overall Length | 4.6 mm |
| Width | 2.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `KMR231NGLFS` |
| JLCPCB | [`C221679`](https://jlcpcb.com/partdetail/C221679) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Contact A | passive |
| 2 | Contact B | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



C&K KMR 2 series, 24 August 2021 via LCSC C221679. Page 1 identifies 231 standard silver 3 N, NG without ground pin, LFS silver finish. Page 2 NG outline, circuit and lands. Exact listing photograph saved under queue/601_1100/evidence/601/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_tactile_surface_mount_ck_kmr231nglfs)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `tactile` |
| 4 | `surface_mount` |
| 14 | `ck` |
| 15 | `kmr231nglfs` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_tactile_surface_mount_ck_kmr231nglfs.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_tactile_surface_mount_ck_kmr231nglfs.kicad_mod) |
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
| **Sw push 1p1t no ck kmr2** | — | [STEP](data/kicad_models/Button_Switch_SMD.3dshapes/SW_Push_1P1T_NO_CK_KMR2.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_tactile_surface_mount_ck_kmr231nglfs)



[Browse this category](../../navigation/electronic/switch/tactile/surface_mount/ck/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).