# Infineon Cypress CY8C29466-24SXI PSoC 1 mixed-signal microcontroller, 32 KB flash, wide SOIC-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/psoc_1/soic_28_wide/infineon/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2FR80V`** or the three words **dinosaur smart chest**.






## Drawing and model handoff

- **assembly** — Check ISSP loading on P1.1/P1.0 and XRES. Confirm SMP treatment for direct 5 V operation. Confirm programmed routing and firmware.
- **board evidence** — U1 maps all 28 pads. 1&#x2013;8 analog headers, 9/12/22 open, 10 LED via R2, 11 switch, 13/15 clock/data, 14 ground, 16&#x2013;18/20 outputs, 19 reset, 21/23 UART, 24&#x2013;27 inputs, 28 5 V. Check user configuration.
- **dimensions** — 51-85026 H. Moulding 7.39&#x2013;7.62 &#x00D7; 17.70&#x2013;18.11 mm. Span 10.01&#x2013;10.64, height 2.33&#x2013;2.67.
- **land pattern** — No exposed pad. KiCad rows 9.30 and lands 2.05 &#x00D7; 0.60. Gainer 9.095 and 2.20 &#x00D7; 0.60. Same 1.27 pitch after rotation and 0.635 mm origin compensation.
- **marking** — P. 51 locates the index. SparkFun DEV-08480 shows faint lines but no safely transcribable full code. Retain index only pending clearer evidence.
- **model reference** — KiCad SOIC-28W scaled to 2.67 mm maximum height. Generic leads and pin indicator.
- **orientation** — Top with pin 1 upper left. Rotate Fig. 22 anticlockwise by a quarter turn.
- **package reference** — Industrial 300 mil wide SOIC, SXI. Exclude 210 mil PVXI and 44-pin AXI. Suffix T changes packing.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Infineon |
| OOMP ID | `electronic_ic_microcontroller_psoc_1_soic_28_wide_infineon_cy8c29466_24sxi` |
| Type | IC |
| Package / style | soic 28 wide |
| Outline | 10.3 &#x00D7; 17.9 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | M8C up to 24 MHz |
| Io | 24 digital I/O |
| Memory | 32 KB flash, 2 KB RAM |
| Supply | 3.0 to 5.25 V without SMP |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Infineon Cypress CY8C29466-24SXI PSoC 1 mixed-signal microcontroller, 32 KB flash, wide SOIC-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 7.5 mm |
| Height | 2.67 mm |
| Lead Pitch | 1.27 mm |
| Length | 10.3 mm |
| Width | 17.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CY8C29466-24SXI` |
| JLCPCB | [`C1338022`](https://jlcpcb.com/partdetail/C1338022) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | P0_7 | bidirectional |
| 2 | P0_5 | bidirectional |
| 3 | P0_3 | bidirectional |
| 4 | P0_1 | bidirectional |
| 5 | P2_7 | bidirectional |
| 6 | P2_5 | bidirectional |
| 7 | P2_3 | bidirectional |
| 8 | P2_1 | bidirectional |
| 9 | SMP | passive |
| 10 | P1_7 | bidirectional |
| 11 | P1_5 | bidirectional |
| 12 | P1_3 | bidirectional |
| 13 | P1_1 | bidirectional |
| 14 | VSS | power_in |
| 15 | P1_0 | bidirectional |
| 16 | P1_2 | bidirectional |
| 17 | P1_4 | bidirectional |
| 18 | P1_6 | bidirectional |
| 19 | XRES | input |
| 20 | P2_0 | bidirectional |
| 21 | P2_2 | bidirectional |
| 22 | P2_4 | bidirectional |
| 23 | P2_6 | bidirectional |
| 24 | P0_0 | bidirectional |
| 25 | P0_2 | bidirectional |
| 26 | P0_4 | bidirectional |
| 27 | P0_6 | bidirectional |
| 28 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Cypress 38-12013 Rev AD with Infineon cover, PDF pp. 2, 11, 51 and 57. SparkFun Gainer DEV-08480 https://cdn.sparkfun.com//assets/parts/1/3/6/1/08480-03-L.jpg saved as queue/301_600/evidence/501/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_psoc_1_soic_28_wide_infineon_cy8c29466_24sxi)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `psoc_1` |
| 5 | `soic_28_wide` |
| 14 | `infineon` |
| 15 | `cy8c29466_24sxi` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_psoc_1_soic_28_wide_infineon_cy8c29466_24sxi.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_psoc_1_soic_28_wide_infineon_cy8c29466_24sxi.kicad_mod) |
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
| **Soic-28w 7.5x17.9mm p1.27mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SOIC-28W_7.5x17.9mm_P1.27mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_psoc_1_soic_28_wide_infineon_cy8c29466_24sxi)



[Browse this category](../../navigation/electronic/ic/microcontroller/psoc_1/soic_28_wide/infineon/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).