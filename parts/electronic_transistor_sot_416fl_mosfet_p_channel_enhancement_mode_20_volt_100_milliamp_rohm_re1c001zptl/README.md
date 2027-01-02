# ROHM RE1C001ZPTL &#x2212;20 V 100 mA P-channel MOSFET in SOT-416FL

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/sot_416fl/mosfet/p_channel/enhancement_mode/20_volt/100_milliamp/rohm/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`94E40P`** or the three words **truth entire ceiling**.






## Drawing and model handoff

- **assembly** — Review source and gate tie and body diode function on SNO. Check nRF9160 pad overlap, RP2350 board side, stencil and the precise package before assembly. Do not assume full enhancement at threshold.
- **board evidence** — TRANS-15421 Q1 on three SparkFun boards. nRF9160 explicitly names order, RTC_INT gate and VSYS source, 0.254 &#x00D7; 0.4826 lands on 1.4224 rows. RP2350 BAT_SW gate and 3.3 V source, original MR180 backside explains mirrored Y. MicroMod SNO uses P1 and P2 tied to EXT_RESET, P3 RESET_N, 1.10 row spacing and 0.40/0.50 &#x00D7; 0.70 lands.
- **dimensions** — ROHM EMT3F package from RE1C002UN p. 10. Body 1.50&#x2013;1.70 &#x00D7; 0.76&#x2013;0.96 mm, span 1.50&#x2013;1.70 mm, height 0.65&#x2013;0.85 mm. No reliance on conflicting EMT3 outline for flat leads.
- **land pattern** — Use RP2350 0.46 &#x00D7; 0.65 lands on rows 1.15 mm apart, paired gates and sources 1.0 apart. Engineering selection. Terminal position diagrams are not stencil recommendations.
- **marking** — RX on p. 1 and C703629 photograph, paired leads down. Omit additional production marks. Related EMT3 marking note shows production dots at right. Position, tone and lettering approximate.
- **model reference** — Reuse rank 9 ROHM EMT3F midpoint geometry for display. Flat leads based on exact product photo and p. 1. Different transistor and electrical ratings.
- **orientation** — Top view paired leads below. Gate 1 lower left, source 2 lower right, drain 3 above. Gate protection and body diode per p. 1.
- **package reference** — EMT3F, SC-89, SOT-416FL per p. 1 and exact DigiKey listing RE1C001ZPTLCT-ND. 3000 per 180 mm TL reel. Resolve inconsistent p. 10 EMT3 drawing with manufacturer before production.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | ROHM |
| OOMP ID | `electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl` |
| Type | Transistor |
| Package / style | sot 416fl |
| Outline | 1.6 &#x00D7; 1.6 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Continuous drain current | &#x00B1;100 mA at 25 &#x00B0;C |
| Drain source voltage | &#x2212;20 V |
| Gate source voltage | &#x00B1;10 V |
| Gate threshold | &#x2212;0.3 to &#x2212;1.0 V at &#x2212;100 &#x00B5;A |
| Maximum junction temperature | 150 &#x00B0;C |
| On resistance | 3.8 &#x03A9; maximum at &#x2212;4.5 V and &#x2212;100 mA or 40 &#x03A9; at &#x2212;1.2 V and &#x2212;1 mA, pulsed |
| Power dissipation | 150 mW on reference lands at 25 &#x00B0;C |





## Engineering drawings


[![ROHM RE1C001ZPTL &#x2212;20 V 100 mA P-channel MOSFET in SOT-416FL A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 0.86 mm |
| Height | 0.75 mm |
| Length | 1.6 mm |
| Outer Lead Spacing | 1.0 mm |
| Terminal Pitch | 0.5 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RE1C001ZPTL` |
| JLCPCB | [`C703629`](https://jlcpcb.com/partdetail/C703629) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | G | input |
| 2 | S | passive |
| 3 | D | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



ROHM RE1C001ZP Rev.001 2016-07-27 via C703629. TL, RX, ratings and GSD p. 1, electrical limits p. 2. P. 10 depicts different EMT3 gull wings. Use EMT3F package drawing in RE1C002UNTCL p. 10 (rank 9) for illustration only. See queue/601_1100/evidence/646/ for DigiKey listing, photo and related EMT3 marking note.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `sot_416fl` |
| 4 | `mosfet` |
| 5 | `p_channel` |
| 6 | `enhancement_mode` |
| 7 | `20_volt` |
| 8 | `100_milliamp` |
| 14 | `rohm` |
| 15 | `re1c001zptl` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl)



[Browse this category](../../navigation/electronic/transistor/sot_416fl/mosfet/p_channel/enhancement_mode/20_volt/100_milliamp/rohm/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).