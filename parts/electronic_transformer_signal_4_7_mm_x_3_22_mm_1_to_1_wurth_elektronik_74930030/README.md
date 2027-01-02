# W&#x00FC;rth Elektronik 74930030 WE-STST 1:1 Ethernet signal transformer with PoE

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transformer/signal/4_7_mm_x_3_22_mm/1_to_1/wurth_elektronik/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7QYW0J`** or the three words **shoot speed canvas**.






## Drawing and model handoff

- **assembly** — Hold for split-pad registration and electrical review of the capacitive secondary link. The p2 turns ratio uses a short at 3&#x2013;4. A shared land bypasses C22. Check isolation spacing and polarity.
- **board evidence** — Original SparkFun MicroMod Single Pair Ethernet Function Board working.sch and working.brd identify T1 R90 COMP-16426 in ADIN1110 library, 74930030. 1/2 via C1/C2, 5 to C21, 6 DA&#x2212;, 7 DA+. C22 470 nF between 3 and 4, R23 on 3.
- **dimensions** — 4.70 &#x00B1;0.20 &#x00D7; 3.22 &#x00B1;0.20, height 2.90 max. Split contacts per underside detail A. Maximum height illustrated.
- **land pattern** — SparkFun split-pad layout for ADIN1110. 1.20 &#x00D7; 0.41 pads except 3 and 4 at 0.40 &#x00D7; 0.41. Vendor p1 combines 3 and 4 and shows 0.50 at pad 5. Keep vias and traces out from under transformer.
- **marking** — Pin 1 dot only per p1 and PCN_UtSTST_20210629 for date codes from 2021-06-01. Earlier and representative DigiKey images may lack dot. No text.
- **model reference** — Ferrite plate, flanges, enamelled winding and plated contacts. PCN_UtSTST_20260510 changes wire and winding radius without fit or function change. Approximate winding texture, terminal profile and dot contrast.
- **orientation** — Top view per p1. Pin 1 lower left, split pair 3 outer and 4 inner at upper left. Do not mirror from bottom view.
- **package reference** — WE-STST 74930030 rev 003.000 p1. Four windings, seven terminals. Dotted ends 1, 5, 6 and 3. N1 between 1 and 5, N4 5&#x2013;2, N2 6&#x2013;4 and N3 3&#x2013;7.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | W&#x00FC;rth Elektronik |
| OOMP ID | `electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030` |
| Type | Transformer |
| Package / style | signal |
| Outline | 4.7 &#x00D7; 3.22 mm |
| Documented pins | 7 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Inductance conditions | 100 kHz, 100 mV at 8 mA |
| Inductance min uh | 350 |
| Insertion loss | 1 dB max over 1&#x2013;100 MHz |
| Insulation test vrms | 1500 minimum for 1 min |
| Operating temperature c | &#x2212;40 to +105 |
| Poe current per center tap ma | 350 |
| Turns ratio | 1:1 &#x00B1;1% from 1&#x2013;2 to 6&#x2013;7 with 3&#x2013;4 shorted |





## Engineering drawings


[![W&#x00FC;rth Elektronik 74930030 WE-STST 1:1 Ethernet signal transformer with PoE A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.9 mm |
| Height Max | 2.9 mm |
| Length | 4.7 mm |
| Width | 3.22 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `74930030` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | N1_DOT | passive |
| 2 | N4_END | passive |
| 3 | N3_DOT | passive |
| 4 | N2_END | passive |
| 5 | CT_N1_N4_DOT | passive |
| 6 | N2_DOT | passive |
| 7 | N3_END | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://fr.farnell.com/en-FR/wurth-elektronik/74930030/xfmr-10-100-1000-base-t-poe-1/dp/3584508)



W&#x00FC;rth 74930030 rev 003.000 pp1&#x2013;2 via Farnell, identical to manufacturer PDF. Marking and core changes in queue/601_1100/evidence/780. Split secondary pads reproduce SparkFun T1 only. Do not substitute for the common 3&#x2013;4 land in the reference layout.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transformer` |
| 3 | `signal` |
| 4 | `4_7_mm_x_3_22_mm` |
| 5 | `1_to_1` |
| 14 | `wurth_elektronik` |
| 15 | `74930030` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030)



[Browse this category](../../navigation/electronic/transformer/signal/4_7_mm_x_3_22_mm/1_to_1/wurth_elektronik/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).