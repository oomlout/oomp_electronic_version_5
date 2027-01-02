# Vishay Siliconix SI2309DS-T1-E3 &#x2212;60 V P-channel MOSFET, SOT-23

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/sot_23/mosfet/p_channel/enhancement_mode/60_volt/1_25_amp/vishay_siliconix/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2RHADH`** or the three words **egg mutual lawn**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check reverse feed path, body diode, gate limit and USB current.
- **board evidence** — Q1 on sparkfun_red_board_edge_red_board_edge. Si2309DS SOT23-3. Pin 1 GND, 2 5V and 3 USBVCC, consistent with P-channel gate, source and drain. Two bottom pads at 1.90 spacing. Schematic unavailable.
- **dimensions** — Vishay 71196 limits in mm. D 2.80&#x2013;3.04, E 2.10&#x2013;2.64, E1 1.20&#x2013;1.40 and A 0.89&#x2013;1.12. Pitch e 0.95 BSC and e1 1.90 BSC. Lead b 0.35&#x2013;0.50, c 0.085&#x2013;0.18 and L 0.40&#x2013;0.60. Verify the installed revision before fabrication.
- **land pattern** — KiCad SOT-23 1.475 by 0.60 pads on 1.875 mm rows versus original 0.90 by 0.80 on approximately 2.10 rows. Check overlap and USB current drop.
- **marking** — P. 1 A9 marking code. Omit any variable fields. Typography and placement indicative.
- **model reference** — Manufacturer package outline 71196 supplies limits only. KiCad SOT-23 STEP spans 2.50 across leads by 3.00 body length within the drawing limits. Display height scaled to 1.12. The depicted 1.30 body width is illustrative.
- **orientation** — Top view with single lead to right. Gate 1 upper left, source 2 lower left, drain 3 right. Check conduction from USBVCC and reverse supply paths.
- **package reference** — SOT-23 (TO-236), three leads. Vishay Siliconix document 71196, drawing 5479 Rev K.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Vishay Siliconix |
| OOMP ID | `electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_60_volt_1_25_amp_vishay_siliconix_si2309ds_t1_e3` |
| Type | Transistor |
| Package / style | sot 23 |
| Outline | 3.0 &#x00D7; 1.3 mm |
| Documented pins | 3 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Drain current | &#x2212;1.25 A at 25 &#x00B0;C, &#x2212;0.85 A at 70 &#x00B0;C for t &#x2264;5 s on FR4. Derate under actual board and thermal conditions. |
| Drain source voltage | &#x2212;60 V maximum |
| Gate source voltage | &#x00B1;20 V maximum |
| Junction temperature | &#x2212;55 to +150 &#x00B0;C |
| On resistance | 340 m&#x03A9; max at &#x2212;10 V, &#x2212;1.25 A. 550 m&#x03A9; max at &#x2212;4.5 V, &#x2212;1 A. |





## Engineering drawings


[![Vishay Siliconix SI2309DS-T1-E3 &#x2212;60 V P-channel MOSFET, SOT-23 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Length Max | 3.04 mm |
| Body Length Min | 2.8 mm |
| Body Width Max | 1.4 mm |
| Body Width Min | 1.2 mm |
| Height | 1.12 mm |
| Lead Length Max | 0.6 mm |
| Lead Length Min | 0.4 mm |
| Lead Pitch | 0.95 mm |
| Lead Span | 2.5 mm |
| Lead Thickness Max | 0.18 mm |
| Lead Thickness Min | 0.085 mm |
| Lead Width Max | 0.5 mm |
| Lead Width Min | 0.35 mm |
| Length | 3.0 mm |
| Maximum Height | 1.12 mm |
| Minimum Height | 0.89 mm |
| Outer Pin Pitch | 1.9 mm |
| Overall Width Across Leads Max | 2.64 mm |
| Overall Width Across Leads Min | 2.1 mm |
| Width | 1.3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SI2309DS-T1-E3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | G | input |
| 2 | S | passive |
| 3 | D | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/vishay-siliconix/SI2309DS-T1-E3/1656343)



Vishay Siliconix Si2309DS pp. 1&#x2013;2. Pb-free T1-E3 order, ratings, G/S/D and A9 mark. Package limits from the separate Vishay Siliconix SOT-23 (TO-236) three-lead outline, document 71196, DWG 5479 Rev K, 9 July 2001, p. 1. https://www.vishay.com/docs/71196/71196.pdf





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_60_volt_1_25_amp_vishay_siliconix_si2309ds_t1_e3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `sot_23` |
| 4 | `mosfet` |
| 5 | `p_channel` |
| 6 | `enhancement_mode` |
| 7 | `60_volt` |
| 8 | `1_25_amp` |
| 14 | `vishay_siliconix` |
| 15 | `si2309ds_t1_e3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_60_volt_1_25_amp_vishay_siliconix_si2309ds_t1_e3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_60_volt_1_25_amp_vishay_siliconix_si2309ds_t1_e3.kicad_mod) |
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
| **Sot-23** | — | [STEP](data/kicad_models/Package_TO_SOT_SMD.3dshapes/SOT-23.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_60_volt_1_25_amp_vishay_siliconix_si2309ds_t1_e3)



[Browse this category](../../navigation/electronic/transistor/sot_23/mosfet/p_channel/enhancement_mode/60_volt/1_25_amp/vishay_siliconix/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).