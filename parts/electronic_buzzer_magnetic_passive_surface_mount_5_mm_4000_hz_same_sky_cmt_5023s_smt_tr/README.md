# Same Sky CMT-5023S-SMT-TR passive magnetic buzzer, 5 mm SMT, 4 kHz

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/buzzer/magnetic/passive/surface_mount/5_mm/4000_hz/same_sky/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`ZINQOD`** or the three words **bone endless phone**.






## Drawing and model handoff

- **assembly** — Candidate only. Resolve size and polarity before Circuit Playground use. Check all three joints on both boards, transistor and clamp current, duty and port clearance.
- **board evidence** — Adafruit CLUE SP1 positive at 3.3 V, negative switched by Q1 BSS138 with D6 clamp. Circuit Playground SP1 value 8MM conflicts with 5 mm body and polarity is reversed with negative at 3.3 V and positive switched by MMBT2222 Q1 with D4 clamp.
- **dimensions** — 5 &#x00B1;0.3 square, 2 &#x00B1;0.1 high. &#x00D8;0.8 central sound port. Corner cut 1.4 at 45 degrees.
- **land pattern** — Page 2 top view 1.70 &#x00D7; 1.00 copper on 3.60 &#x00D7; 3.50 centres including unnumbered anchor. Legacy lands 1.50 &#x00D7; 1.00 at X &#x2212;2.6 and +2.5, Y +1.6 and &#x2212;1.8 leave only partial toe overlap.
- **marking** — Positive dot per p.2 and DigiKey photo. Omit variable week and year.
- **model reference** — Display model uses port, corner and termination layout from drawing. Seam, diaphragm, recess depth and contact wraps approximate.
- **orientation** — Top view port up, chamfer top right. Dot at positive lower left. Negative lower right and isolated support upper left.
- **package reference** — CMT-5023S-SMT-TR LCP case, tin terminals. Mechanical drawing p.2.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Same Sky |
| OOMP ID | `electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr` |
| Type | Buzzer |
| Package / style | magnetic |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Coil resistance | 12 &#x00B1;3 &#x03A9; |
| Drive | External 4 kHz square wave, 50% duty, 3 V zero to peak rated, 2 to 4 V operating |
| Maximum current ma | 110 |
| Operating temperature | &#x2212;30 to +70 &#x00B0;C |
| Sound pressure | 80 dBA minimum at rated drive, 10 cm |





## Engineering drawings


[![Same Sky CMT-5023S-SMT-TR passive magnetic buzzer, 5 mm SMT, 4 kHz A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.0 mm |
| Length | 5.0 mm |
| Port Diameter | 0.8 mm |
| Terminal Length | 1.5 mm |
| Terminal Width | 0.8 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CMT-5023S-SMT-TR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | + | passive |
| 2 | - | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/CMT-5023S-SMT-TR/6012414)



CUI Devices (now Same Sky) 2019-11-22 pp.1&#x2013;2, DigiKey 6012414. Mechanical candidate only. Check legacy pad overlap and reversed Circuit Playground connection.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `buzzer` |
| 3 | `magnetic` |
| 4 | `passive` |
| 5 | `surface_mount` |
| 6 | `5_mm` |
| 7 | `4000_hz` |
| 14 | `same_sky` |
| 15 | `cmt_5023s_smt_tr` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr)



[Browse this category](../../navigation/electronic/buzzer/magnetic/passive/surface_mount/5_mm/4000_hz/same_sky/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).