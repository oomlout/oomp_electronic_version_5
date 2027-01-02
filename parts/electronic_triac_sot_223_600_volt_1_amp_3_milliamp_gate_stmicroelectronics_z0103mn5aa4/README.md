# ST Z0103MN5AA4 600 V 1 A sensitive-gate TRIAC, SOT-223

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/triac/sot_223/600_volt/1_amp/3_milliamp_gate/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`75Y7MG`** or the three words **response breeze range**.






## Drawing and model handoff

- **assembly** — Verify trigger current in the actual quadrant, thermal design, peak transients, clearance and creepage. Treat the metal tab as live.
- **board evidence** — Rank 49. Sixteen 2.3114 mm pitch layouts with tab HV. Eight EL Sequencer centre pads open. Eight EL Escudo Dos centre pads have distinct N$ net names, originals missing. Confirm no unintended connection before use. No automatic matches.
- **dimensions** — Body 6.5 &#x00D7; 3.5 mm typical, overall span 7.0 mm, height 1.80 mm maximum and 2.30 mm lead pitch.
- **land pattern** — Four pad numbers with tab 4. KiCad offsets &#x00B1;3.15 mm on 2.30 pitch, small lands 2 &#x00D7; 1.5 mm. Compare ST figure 15 before substitution. Route pads 2 and 4 to one net.
- **marking** — Z3M derived from Z3y for Z0103yN 5AA4, table 9, where y is M. C163595 photo https://rs.jlcpcb.com/smt-static/inner/image/component/8821303013118173184-C163595/C163595-%E7%99%BD.jpg shows the tab and branding. Use code alone, omit variable codes. Alignment illustrative.
- **model reference** — KiCad SOT-223 7 &#x00D7; 6.5 &#x00D7; 1.7 mm, tab to right, three leads to left. Generic lead geometry and finish.
- **orientation** — With leads down, A1 at left, A2 centre, G right. Tab 4 internally common with A2. KiCad hides its A4 label and stacks the pin on A2.
- **package reference** — Z0103MN, 5AA4 tape and reel. M is 600 V, N is the SOT-223 package. Z0103NN is the 800 V type.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_triac_sot_223_600_volt_1_amp_3_milliamp_gate_stmicroelectronics_z0103mn5aa4` |
| Type | Triac |
| Package / style | sot 223 |
| Outline | 6.5 &#x00D7; 3.5 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Gate trigger current | 3 mA maximum in quadrants I, II, III and 5 mA in IV at 25 &#x00B0;C |
| Holding current | 7 mA maximum at 25 &#x00B0;C |
| Junction temperature | &#x2212;40 to +125 &#x00B0;C |
| Repetitive peak voltage | 600 V. Voltage code M per ST p. 6. Disregard the conflicting 800 V distributor field. |
| Rms current | 1 A with tab at 90 &#x00B0;C under the stated sine-wave conditions |





## Engineering drawings


[![ST Z0103MN5AA4 600 V 1 A sensitive-gate TRIAC, SOT-223 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.7 mm |
| Lead Pitch | 2.3 mm |
| Lead Span | 7.0 mm |
| Length | 6.5 mm |
| Maximum Height | 1.8 mm |
| Width | 3.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `Z0103MN5AA4` |
| JLCPCB | [`C163595`](https://jlcpcb.com/partdetail/C163595) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | A1 | passive |
| 2 | A2 | passive |
| 3 | G | input |
| 4 | A2 (tab) | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ST Z01 Doc ID 7474 Rev 10, SOT-223 terminal diagram p. 1, tables 1&#x2013;2 p. 2, order scheme pp. 6&#x2013;7, drawing and recommended pads p. 8, table 9 marking p. 11.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_triac_sot_223_600_volt_1_amp_3_milliamp_gate_stmicroelectronics_z0103mn5aa4)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `triac` |
| 3 | `sot_223` |
| 4 | `600_volt` |
| 5 | `1_amp` |
| 6 | `3_milliamp_gate` |
| 14 | `stmicroelectronics` |
| 15 | `z0103mn5aa4` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_triac_sot_223_600_volt_1_amp_3_milliamp_gate_stmicroelectronics_z0103mn5aa4.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_triac_sot_223_600_volt_1_amp_3_milliamp_gate_stmicroelectronics_z0103mn5aa4.kicad_mod) |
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
| **Sot-223** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-223.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_triac_sot_223_600_volt_1_amp_3_milliamp_gate_stmicroelectronics_z0103mn5aa4)



[Browse this category](../../navigation/electronic/triac/sot_223/600_volt/1_amp/3_milliamp_gate/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).