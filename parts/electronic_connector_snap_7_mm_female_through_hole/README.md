# LilyPad female fabric snap, nominal 7 mm (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/connector/snap/7_mm/female/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`3H95AI`** or the three words **float fragile release**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check engagement, retention, barrel clearance and solder process on the physical pair.
- **board evidence** — DEV-10941 SimpleSnap JP3&#x2013;JP13. SparkFun guide and upstream README confirm female fabric snaps mating to rank 660. Board MR0 on bottom, &#x00D8;2.921 drill with &#x00D8;4.572 pad plus nominal &#x00D8;8.001 copper polygon centreline, mask and segmented paste. All 11 coordinates and signals match the male board. DEV-10941 is a complete battery board. Need socket order, barrel projection, flange, stud fit, retention and soldering data. No standalone drawing found.
- **dimensions** — Board pad and drill from Eagle. Flange scaled visually from 50 mm board photo. Stud, barrel, spring and sewing hole details estimated.
- **land pattern** — See ranked_intake --batch 601_1100 659 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 659. Approximate illustration only.
- **orientation** — Back of board, single plated contact. Mates with rank 660 at JP3 through JP13.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 659, JP10, JP11, JP12, JP13, JP3, JP4, JP5, JP6, JP7, JP8, JP9. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_connector_snap_7_mm_female_through_hole` |
| Type | Connector |
| Package / style | snap |
| Documented pins | 1 |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Check engagement, retention, barrel clearance and solder process on the physical pair.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Drill | 2.921 mm |
| Estimated Barrel Diameter | 2.7 mm |
| Estimated Flange Diameter | 7 mm |
| Pad Diameter | 4.572 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | Pin_1 | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_connector_snap_7_mm_female_through_hole)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `connector` |
| 3 | `snap` |
| 4 | `7_mm` |
| 5 | `female` |
| 6 | `through_hole` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_connector_snap_7_mm_female_through_hole.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_snap_7_mm_female_through_hole)



[Browse this category](../../navigation/electronic/connector/snap/7_mm/female/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).