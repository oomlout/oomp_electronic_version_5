# 5 mm yellow right-angle indicator (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/5_mm/yellow/right_angle/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`6300NT`** or the three words **orbit effort sea**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify lead diagonal and plating allowance for 0.60 mm drill. Exclude 0.50 mm square leads.
- **board evidence** — RedBoard Edge legacy_kicad/RedBoard_Edge.sch F4 D2 yellow DIO-13843 RXI, D3 green DIO-13847 TXO, D4 red DIO-13844 GND, D5 blue DIO-13890 GND. All K1 at +1.27, A2 at &#x2212;1.27, lens towards +Y. Board drills 0.60 mm, 1.2 lands. Dialight 550-xx07 p.1 matches cathode side, 6.1 &#x00D7; 9.02 body, 5.21 setback and 4.83 lens but specifies 1.02 or 1.22 holes, no blue option shown. Rank 675 green alternate WP1503CB/GD 0.50 square leads have 0.707 diagonal and cannot fit. Need BOM/production drill file or independent redesign approval. Split by all four colours. See evidence/734/excluded/drawing.pdf.
- **dimensions** — Board pitch, drill and land measured. Approximate the housing and lens with the 550 series outline only. Lead diameter illustrative.
- **land pattern** — See ranked_intake --batch 601_1100 734 --pads for original board lands. No production footprint assigned.
- **marking** — Omit production text. No verified package artwork.
- **model reference** — kicad_agents/ranked_reference_models.py rank 734. Approximate illustration only.
- **orientation** — RedBoard Edge D2 DIO-13843. Lens toward +Y. Pin 1 cathode at +1.27, pin 2 anode at -1.27.
- **package reference** — queue/601_1100/oomp_601_1100_full.json rank 734, D2. See queue/601_1100/research.json and queue/board_references.md.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_led_5_mm_yellow_right_angle_2_54_mm_pitch` |
| Type | LED |
| Package / style | 5 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Colour | yellow |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

Generic interface for layout review only. No manufacturer order verified. Verify lead diagonal and plating allowance for 0.60 mm drill. Exclude 0.50 mm square leads.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Drill | 0.6 mm |
| Contact Pitch | 2.54 mm |
| Estimated Length | 9.02 mm |
| Estimated Lens Diameter | 4.83 mm |
| Estimated Width | 6.1 mm |
| Land Diameter | 1.2 mm |






## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K | passive |
| 2 | A | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_5_mm_yellow_right_angle_2_54_mm_pitch)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `5_mm` |
| 4 | `yellow` |
| 5 | `right_angle` |
| 6 | `2_54_mm_pitch` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_5_mm_yellow_right_angle_2_54_mm_pitch.kicad_sym) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_5_mm_yellow_right_angle_2_54_mm_pitch)



[Browse this category](../../navigation/electronic/led/5_mm/yellow/right_angle/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).