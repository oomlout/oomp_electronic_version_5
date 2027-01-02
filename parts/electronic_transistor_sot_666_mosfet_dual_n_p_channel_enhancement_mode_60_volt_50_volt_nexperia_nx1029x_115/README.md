# Nexperia NX1029X,115 complementary N/P-channel MOSFET pair, SOT666

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/sot_666/mosfet/dual_n_p_channel/enhancement_mode/60_volt_50_volt/nexperia/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`725JCV`** or the three words **reject labor denial**.






## Drawing and model handoff

- **assembly** — Check enable polarity, low-voltage gate drive and body diode directions before fitting.
- **board evidence** — Rank 191 exact order overrides generic SOT563 value. Project N source GND and P source VBAT. N drain 6 and P gate 5 tied together. Verify solder overlap on original pattern.
- **dimensions** — 1.6 &#x00D7; 1.2 mm body, 1.6 mm lead span, 0.55 mm height and 0.5 mm pitch.
- **land pattern** — KiCad SOT-666 agrees with Fig. 31 staggered pad widths. Check stencil and copper vs legacy uniform 0.56 &#x00D7; 0.32 mm lands.
- **marking** — AD per Table 4 and C489243 photo. Pin 1 dot per Fig. 30.
- **model reference** — Drawing-based flat leads and mould with index, since the two-colour STEP lacks a distinct dot. Taper and lead embedment approximated.
- **orientation** — Index at lower left when reading AD. Rotate clockwise to put pin 1 upper left.
- **package reference** — Nexperia SOT666, 6 flat leads. Source 1 is N, source 4 is P.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nexperia |
| OOMP ID | `electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115` |
| Type | Transistor |
| Package / style | sot 666 |
| Outline | 1.6 &#x00D7; 1.6 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Gate voltage | &#x00B1;20 V maximum |
| N channel | 60 V, 330 mA at VGS = 10 V and 25 &#x00B0;C under stated PCB conditions |
| P channel | &#x2212;50 V, &#x2212;170 mA at VGS = &#x2212;10 V and 25 &#x00B0;C under stated PCB conditions |





## Engineering drawings


[![Nexperia NX1029X,115 complementary N/P-channel MOSFET pair, SOT666 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 1.2 mm |
| Height | 0.55 mm |
| Lead Pitch | 0.5 mm |
| Length | 1.6 mm |
| Width | 1.6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NX1029X,115` |
| JLCPCB | [`C489243`](https://jlcpcb.com/partdetail/C489243) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | S1 | passive |
| 2 | G1 | input |
| 3 | D2 | passive |
| 4 | S2 | passive |
| 5 | G2 | input |
| 6 | D1 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Nexperia NX1029X 28 December 2022. Tables 1&#x2013;4 pp. 1&#x2013;2, SOT666 Figs. 30&#x2013;31 pp. 15&#x2013;16. JLCPCB C489243 photograph.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `sot_666` |
| 4 | `mosfet` |
| 5 | `dual_n_p_channel` |
| 6 | `enhancement_mode` |
| 7 | `60_volt_50_volt` |
| 14 | `nexperia` |
| 15 | `nx1029x_115` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115.kicad_mod) |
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
| **Sot-666** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-666.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115)



[Browse this category](../../navigation/electronic/transistor/sot_666/mosfet/dual_n_p_channel/enhancement_mode/60_volt_50_volt/nexperia/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).