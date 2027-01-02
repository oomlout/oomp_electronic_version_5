# STMicroelectronics TSV524IQ4T low-power quad rail-to-rail operational amplifier, QFN-16

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/amplifier/operational_amplifier/qfn_16_ep/stmicroelectronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`50FBPI`** or the three words **lesson net dress**.






## Drawing and model handoff

- **assembly** — EP may connect to VCC- or float. Check battery range against 2.7 to 5.5 V, input and ADC limits and stencil.
- **board evidence** — MicroMod Artemis U2 IC-15092. ADC0 and ADC1 to 1 and 12, divided voltages to 4 and 9. Feedback 15/16, 5/6, 7/8, 13/14. V_BATT on 2, 11 GND. Pins 3,10 NC. EP unconnected explicitly allowed p. 2.
- **dimensions** — P. 25 3 x 3 x 0.95, height 0.90&#x2013;1.00. Paddle 1.56&#x2013;1.76 square. Terminal pitch 0.5.
- **land pattern** — Fig. 37 recommends 0.65 x 0.30, EP 1.75. KiCad 0.825 x 0.25, EP 1.70. Source reuses MLX90393 0.9 x 0.29 with 1.6 EP and slight outer-pad offsets. Check stencil.
- **marking** — Table 12 p. 26 K1G for TSV524IQ4T. A part uses K1K. Omit variable codes.
- **model reference** — KiCad QFN 3 x 3 EP 1.7 within tolerance, vertical scale to nominal 0.95. Wettable flank and dot profile illustrative.
- **orientation** — P. 2 top view, pin 1 IN1+ at upper left. Legend angle illustrative.
- **package reference** — Wettable flank QFN16 3 x 3 plus exposed paddle. No TSSOP14 or offset-grade A substitution.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | STMicroelectronics |
| OOMP ID | `electronic_ic_amplifier_operational_amplifier_qfn_16_ep_stmicroelectronics_tsv524iq4t` |
| Type | IC |
| Package / style | qfn 16 ep |
| Outline | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bandwidth | 1.15 MHz typical GBW at 5 V |
| Channels | 4 |
| Packaging | Tape and reel |
| Supply | 2.7 to 5.5 V |
| Temperature | -40 to +125 C |





## Engineering drawings


[![STMicroelectronics TSV524IQ4T low-power quad rail-to-rail operational amplifier, QFN-16 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 1.66 mm |
| Exposed Pad Width | 1.66 mm |
| Height | 0.95 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TSV524IQ4T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | IN1+ | input |
| 2 | VCC+ | power_in |
| 3 | NC | no_connect |
| 4 | IN2+ | input |
| 5 | IN2- | input |
| 6 | OUT2 | output |
| 7 | OUT3 | output |
| 8 | IN3- | input |
| 9 | IN3+ | input |
| 10 | NC | no_connect |
| 11 | VCC- | power_in |
| 12 | IN4+ | input |
| 13 | IN4- | input |
| 14 | OUT4 | output |
| 15 | OUT1 | output |
| 16 | IN1- | input |
| 17 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.st.com/en/amplifiers-and-comparators/tsv524.html)



ST DS8862 Rev 4 pp. 1-2, 24-26. TSV524IQ4T non-A QFN16. SparkFun source TSV524.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_amplifier_operational_amplifier_qfn_16_ep_stmicroelectronics_tsv524iq4t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `amplifier` |
| 4 | `operational_amplifier` |
| 5 | `qfn_16_ep` |
| 14 | `stmicroelectronics` |
| 15 | `tsv524iq4t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_amplifier_operational_amplifier_qfn_16_ep_stmicroelectronics_tsv524iq4t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **KiCad symbol, unit 2** | <img src="data/kicad/kicad_symbol_unit_2.png" alt="KiCad symbol, unit 2" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2.svg) · [PNG](data/kicad/kicad_symbol_unit_2.png) |
| **KiCad symbol, unit 2 (square view)** | <img src="data/kicad/kicad_symbol_unit_2_square.png" alt="KiCad symbol, unit 2 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_2_square.svg) · [PNG](data/kicad/kicad_symbol_unit_2_square.png) |
| **KiCad symbol, unit 3** | <img src="data/kicad/kicad_symbol_unit_3.png" alt="KiCad symbol, unit 3" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3.svg) · [PNG](data/kicad/kicad_symbol_unit_3.png) |
| **KiCad symbol, unit 3 (square view)** | <img src="data/kicad/kicad_symbol_unit_3_square.png" alt="KiCad symbol, unit 3 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_3_square.svg) · [PNG](data/kicad/kicad_symbol_unit_3_square.png) |
| **KiCad symbol, unit 4** | <img src="data/kicad/kicad_symbol_unit_4.png" alt="KiCad symbol, unit 4" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4.svg) · [PNG](data/kicad/kicad_symbol_unit_4.png) |
| **KiCad symbol, unit 4 (square view)** | <img src="data/kicad/kicad_symbol_unit_4_square.png" alt="KiCad symbol, unit 4 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_4_square.svg) · [PNG](data/kicad/kicad_symbol_unit_4_square.png) |
| **KiCad symbol, unit 5** | <img src="data/kicad/kicad_symbol_unit_5.png" alt="KiCad symbol, unit 5" width="160"> | [SVG](data/kicad/kicad_symbol_unit_5.svg) · [PNG](data/kicad/kicad_symbol_unit_5.png) |
| **KiCad symbol, unit 5 (square view)** | <img src="data/kicad/kicad_symbol_unit_5_square.png" alt="KiCad symbol, unit 5 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_5_square.svg) · [PNG](data/kicad/kicad_symbol_unit_5_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_amplifier_operational_amplifier_qfn_16_ep_stmicroelectronics_tsv524iq4t.kicad_mod) |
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
| **Qfn-16-1ep 3x3mm p0.5mm ep1.7x1.7mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-16-1EP_3x3mm_P0.5mm_EP1.7x1.7mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_amplifier_operational_amplifier_qfn_16_ep_stmicroelectronics_tsv524iq4t)



[Browse this category](../../navigation/electronic/ic/amplifier/operational_amplifier/qfn_16_ep/stmicroelectronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).