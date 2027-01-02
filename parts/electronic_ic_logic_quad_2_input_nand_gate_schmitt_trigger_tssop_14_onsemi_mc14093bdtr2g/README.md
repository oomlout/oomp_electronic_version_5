# onsemi MC14093BDTR2G quad two-input Schmitt NAND, TSSOP-14

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/logic/quad_2_input_nand_gate_schmitt_trigger/tssop_14/onsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6XL71X`** or the three words **random ladder fox**.






## Drawing and model handoff

- **assembly** — Hold assembly at the indicated +18V rail. 18 V equals the absolute maximum and provides no positive tolerance or transient margin. Verify actual maximum, Schmitt thresholds and gate drive. Never install another family based on symbol name.
- **board evidence** — Adafruit power switch IC1 value 4093DT in MC14093B-TSSOP14. All pin groups agree. Gates A and B inputs grounded and outputs open. C uses both inputs tied to N$7, D drives GATE. Pin 7 at GND, 14 labelled +18V.
- **dimensions** — Case 948G 5.00 &#x00D7; 4.40 mm body at 6.40 mm full span, 1.20 mm maximum height.
- **land pattern** — Manufacturer p. 10 recommends 1.26 &#x00D7; 0.36 mm lands on 5.80 mm centres. Board uses 5.85 mm centres with matching land size and 0.65 mm pitch.
- **marking** — TSSOP-14 diagram p. 1 fixed lines 14 and 093B. Pin 1 lower left. Omit assembly, lot, date and position-variable dot.
- **model reference** — KiCad TSSOP-14_4.4x5mm_P0.65mm. Nominal display shape with schematic mould details. Typography and placement illustrative.
- **orientation** — Top view pin 1 IN1A. 7 VSS, 14 VDD. KiCad HEF4093B provides gate units and mapped rails only. Apply MC14093B limits and order code.
- **package reference** — onsemi MC14093B/D Rev. 11 August 2025. Pinout, ratings and TSSOP mark p. 1, order p. 2, thresholds pp. 3&#x2013;4, case 948G outline p. 10.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | onsemi |
| OOMP ID | `electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_tssop_14_onsemi_mc14093bdtr2g` |
| Type | IC |
| Package / style | tssop 14 |
| Outline | 5 &#x00D7; 4.4 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Logic | Four independent two-input NAND gates with Schmitt inputs |
| Supply voltage | 3.0 to 18 V, absolute maximum 18 V |
| Temperature | &#x2212;55 to +125 &#x00B0;C ambient |





## Engineering drawings


[![onsemi MC14093BDTR2G quad two-input Schmitt NAND, TSSOP-14 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.2 mm |
| Lead Pitch | 0.65 mm |
| Length | 5 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 6.4 mm |
| Width | 4.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MC14093BDTR2G` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IN1A | input |
| 2 | IN2A | input |
| 3 | OUTA | output |
| 4 | OUTB | output |
| 5 | IN1B | input |
| 6 | IN2B | input |
| 7 | VSS | power_in |
| 8 | IN1C | input |
| 9 | IN2C | input |
| 10 | OUTC | output |
| 11 | OUTD | output |
| 12 | IN1D | input |
| 13 | IN2D | input |
| 14 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.onsemi.com/products/standard-products/logic/logic-gates/mc14093b)



onsemi MC14093B/D Rev. 11 August 2025. Pinout, ratings and TSSOP mark p. 1, order p. 2, thresholds pp. 3&#x2013;4, case 948G outline p. 10.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_tssop_14_onsemi_mc14093bdtr2g)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `logic` |
| 4 | `quad_2_input_nand_gate_schmitt_trigger` |
| 5 | `tssop_14` |
| 14 | `onsemi` |
| 15 | `mc14093bdtr2g` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout and scale reference** | <img src="data/display_render/pinout_preview.webp" alt="Pinout and scale reference" width="160"> | [BLEND](data/display_render/pinout.blend) · [PNG](data/display_render/pinout.png) · [Preview](data/display_render/pinout_preview.webp) |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_tssop_14_onsemi_mc14093bdtr2g.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 10** | <img src="data/kicad/kicad_symbol_unit_10.png" alt="KiCad symbol, unit 10" width="160"> | [SVG](data/kicad/kicad_symbol_unit_10.svg) · [PNG](data/kicad/kicad_symbol_unit_10.png) |
| **KiCad symbol, unit 10 (square view)** | <img src="data/kicad/kicad_symbol_unit_10_square.png" alt="KiCad symbol, unit 10 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_10_square.svg) · [PNG](data/kicad/kicad_symbol_unit_10_square.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **KiCad symbol, unit 2** | <img src="data/kicad/kicad_symbol_unit_2.png" alt="KiCad symbol, unit 2" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2.svg) · [PNG](data/kicad/kicad_symbol_unit_2.png) |
| **KiCad symbol, unit 2 (square view)** | <img src="data/kicad/kicad_symbol_unit_2_square.png" alt="KiCad symbol, unit 2 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2_square.svg) · [PNG](data/kicad/kicad_symbol_unit_2_square.png) |
| **KiCad symbol, unit 3** | <img src="data/kicad/kicad_symbol_unit_3.png" alt="KiCad symbol, unit 3" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3.svg) · [PNG](data/kicad/kicad_symbol_unit_3.png) |
| **KiCad symbol, unit 3 (square view)** | <img src="data/kicad/kicad_symbol_unit_3_square.png" alt="KiCad symbol, unit 3 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3_square.svg) · [PNG](data/kicad/kicad_symbol_unit_3_square.png) |
| **KiCad symbol, unit 4** | <img src="data/kicad/kicad_symbol_unit_4.png" alt="KiCad symbol, unit 4" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4.svg) · [PNG](data/kicad/kicad_symbol_unit_4.png) |
| **KiCad symbol, unit 4 (square view)** | <img src="data/kicad/kicad_symbol_unit_4_square.png" alt="KiCad symbol, unit 4 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4_square.svg) · [PNG](data/kicad/kicad_symbol_unit_4_square.png) |
| **KiCad symbol, unit 5** | <img src="data/kicad/kicad_symbol_unit_5.png" alt="KiCad symbol, unit 5" width="160"> | [SVG](data/kicad/kicad_symbol_unit_5.svg) · [PNG](data/kicad/kicad_symbol_unit_5.png) |
| **KiCad symbol, unit 5 (square view)** | <img src="data/kicad/kicad_symbol_unit_5_square.png" alt="KiCad symbol, unit 5 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_5_square.svg) · [PNG](data/kicad/kicad_symbol_unit_5_square.png) |
| **KiCad symbol, unit 6** | <img src="data/kicad/kicad_symbol_unit_6.png" alt="KiCad symbol, unit 6" width="160"> | [SVG](data/kicad/kicad_symbol_unit_6.svg) · [PNG](data/kicad/kicad_symbol_unit_6.png) |
| **KiCad symbol, unit 6 (square view)** | <img src="data/kicad/kicad_symbol_unit_6_square.png" alt="KiCad symbol, unit 6 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_6_square.svg) · [PNG](data/kicad/kicad_symbol_unit_6_square.png) |
| **KiCad symbol, unit 7** | <img src="data/kicad/kicad_symbol_unit_7.png" alt="KiCad symbol, unit 7" width="160"> | [SVG](data/kicad/kicad_symbol_unit_7.svg) · [PNG](data/kicad/kicad_symbol_unit_7.png) |
| **KiCad symbol, unit 7 (square view)** | <img src="data/kicad/kicad_symbol_unit_7_square.png" alt="KiCad symbol, unit 7 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_7_square.svg) · [PNG](data/kicad/kicad_symbol_unit_7_square.png) |
| **KiCad symbol, unit 8** | <img src="data/kicad/kicad_symbol_unit_8.png" alt="KiCad symbol, unit 8" width="160"> | [SVG](data/kicad/kicad_symbol_unit_8.svg) · [PNG](data/kicad/kicad_symbol_unit_8.png) |
| **KiCad symbol, unit 8 (square view)** | <img src="data/kicad/kicad_symbol_unit_8_square.png" alt="KiCad symbol, unit 8 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_8_square.svg) · [PNG](data/kicad/kicad_symbol_unit_8_square.png) |
| **KiCad symbol, unit 9** | <img src="data/kicad/kicad_symbol_unit_9.png" alt="KiCad symbol, unit 9" width="160"> | [SVG](data/kicad/kicad_symbol_unit_9.svg) · [PNG](data/kicad/kicad_symbol_unit_9.png) |
| **KiCad symbol, unit 9 (square view)** | <img src="data/kicad/kicad_symbol_unit_9_square.png" alt="KiCad symbol, unit 9 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_9_square.svg) · [PNG](data/kicad/kicad_symbol_unit_9_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_tssop_14_onsemi_mc14093bdtr2g.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Pinout sources and scene settings** | — | [JSON](data/display_render/pinout_manifest.json) |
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
| **Tssop-14 4.4x5mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/TSSOP-14_4.4x5mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_tssop_14_onsemi_mc14093bdtr2g)



[Browse this category](../../navigation/electronic/ic/logic/quad_2_input_nand_gate_schmitt_trigger/tssop_14/onsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).