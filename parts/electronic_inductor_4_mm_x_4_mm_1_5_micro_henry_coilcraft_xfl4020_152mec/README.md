# Coilcraft XFL4020-152MEC 1.5 &#x00B5;H shielded moulded power inductor, 20%

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/inductor/4_mm_x_4_mm/1_5_micro_henry/coilcraft/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8ZA7FN`** or the three words **tower crew team**.






## Drawing and model handoff

- **assembly** — Check orientation for switching noise since both nodes switch. Board pitch 2.40 differs by 0.03. Check peak current against L vs I curve, separately from thermal rise.
- **board evidence** — INDUC-13855. Buck-Boost N$1 and N$2, gator:bit N$2 and N$8, respectively U1 TPS63070 pads 11 and 9 on both. Original bars on right. EAGLE R90 rotates both lands. Centre is X 2.20 Y 1.80 in original library.
- **dimensions** — 4.0 &#x00B1;0.3 mm square, 2.10 mm maximum before mounting. Terminal width 0.82 &#x00B1;0.05, length 3.25 typical, inside gap 1.57 &#x00B1;0.25.
- **land pattern** — Coilcraft p. 3 recommends 0.98 &#x00D7; 3.40 pads with 2.37 pitch. Board P$1 left to pad 1, P$2 right to pad 2.
- **marking** — P. 3 marking key C over dash number and line above. C3033018 exact photograph confirms C over 152. Geometry rotated 90&#x00B0; clockwise to match drawing. Manufacturer web image shows 472 as a family example.
- **model reference** — Use 745-3 nominal outline and maximum height. Terminal thickness and radii illustrative. Allow up to 0.13 mm more after mounting per footnote.
- **orientation** — Use p. 3 top view with bar on right, board P$2. Nonpolar, but bar identifies short winding start for high dv/dt. No manufacturer pin numbers.
- **package reference** — XFL4020, composite core, tin-silver over copper terminations. AEC-Q200.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Coilcraft |
| OOMP ID | `electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec` |
| Type | Inductor |
| Package / style | 4 mm x 4 mm |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Ambient temperature | &#x2212;40 to +125 &#x00B0;C with 40 &#x00B0;C rise, 165 &#x00B0;C maximum part |
| Dcr | 14.4 m&#x03A9; typ, 15.8 m&#x03A9; max |
| Inductance | 1.5 &#x00B5;H &#x00B1;20% at 1 MHz, 0.1 Vrms, zero DC |
| Operating voltage | 20 V |
| Rms current | 6.7 / 9.1 A typical at 20 / 40 &#x00B0;C rise |
| Saturation current | 4.1 / 4.4 / 4.6 A typical at 10 / 20 / 30% inductance drop |
| Self resonance | 59 MHz typ |





## Engineering drawings


[![Coilcraft XFL4020-152MEC 1.5 &#x00B5;H shielded moulded power inductor, 20% A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.1 mm |
| Length | 4.0 mm |
| Terminal Gap | 1.57 mm |
| Terminal Length | 3.25 mm |
| Terminal Width | 0.82 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `XFL4020-152MEC` |
| JLCPCB | [`C3033018`](https://jlcpcb.com/partdetail/C3033018) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~ | passive |
| 2 | ~ | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Coilcraft document 745-1 through 745-3 revised 03/10/26. Manufacturer order page and LCSC C3033018. Both boards identify series and value only. E tin-silver and C 7 inch reel selected.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `inductor` |
| 3 | `4_mm_x_4_mm` |
| 4 | `1_5_micro_henry` |
| 14 | `coilcraft` |
| 15 | `xfl4020_152mec` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec)



[Browse this category](../../navigation/electronic/inductor/4_mm_x_4_mm/1_5_micro_henry/coilcraft/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).