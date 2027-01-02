# Alpha & Omega Semiconductor AON3414 30 V N-channel MOSFET DFN3x3A-8L

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/transistor/dfn_3_mm_x_3_mm_8/mosfet/n_channel/enhancement_mode/30_volt/alpha_and_omega_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5BAR1T`** or the three words **market lift law**.






## Drawing and model handoff

- **assembly** — HOLD ASSEMBLY on the Bonnet. No source or gate overlap when centred. Review placement, paste and copper before using this board. Check VGS relative to source, body diode direction and heat spreading.
- **board evidence** — Adafruit RGB Matrix Bonnet Q1 POWERPAK-1212-8 places 1&#x2013;3 on 5.0V, 4 on N$6, 5-8 common on N$5. Host source and gate lands start at Y 1.475 mm with centres at 1.75. Centred nominal terminals end at 1.40 and maximum span reaches 1.45. Host uses a single 2.40 &#x00D7; 2.00 drain land.
- **dimensions** — Nominal mould 2.90 &#x00D7; 2.30, overall 2.90 &#x00D7; 2.80, height 0.80 &#x00B1;0.10, pitch 0.65, contacts 0.30 &#x00D7; 0.38 &#x00D7; 0.15 mm. Mould side draft 10 degrees nominal.
- **land pattern** — PO-00034 recommended pattern. Eight separate 0.40 &#x00D7; 0.58 lands on 0.65 pitch with 3.00 overall span and 2.42 row spacing. Route 5 through 8 to drain.
- **marking** — PD-02210 A specifies 3414 above FAYWLT to the right of the logo, consistent with C177742. Keep 3414 and lower-left dot only. Exclude logo, fab, assembly, date and lot fields.
- **model reference** — PO-00034 nominal outline with eight terminals. Mould draft, edge rounding and index appearance illustrative. No exposed centre drain.
- **orientation** — Top view per marking sheet and PO-00034. Index at lower left. Source pins 1&#x2013;3 and gate 4 along bottom left to right, drains 5&#x2013;8 along top right to left. Datasheet electrical view rotated by a quarter turn.
- **package reference** — AOS DFN3x3A_8L_NEP_P, PO-00034 G. Eight separate contacts without exposed pad. AON3414 supplied on 3000-piece reel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Alpha & Omega Semiconductor |
| OOMP ID | `electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414` |
| Type | Transistor |
| Package / style | dfn 3 mm x 3 mm 8 |
| Outline | 2.9 &#x00D7; 2.8 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Continuous drain current | 10.5 A at 25 &#x00B0;C ambient and 8 A at 70 &#x00B0;C under datasheet PCB and time conditions |
| Drain source voltage | 30 V maximum |
| Gate source voltage | &#x00B1;20 V maximum |
| Junction temperature | &#x2212;55 to +150 &#x00B0;C |
| On resistance | 17 m&#x03A9; maximum at VGS 10 V, 23 m&#x03A9; at 4.5 V |





## Engineering drawings


[![Alpha & Omega Semiconductor AON3414 30 V N-channel MOSFET DFN3x3A-8L A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 2.3 mm |
| Height | 0.8 mm |
| Lead Pitch | 0.65 mm |
| Length | 2.9 mm |
| Maximum Height | 0.9 mm |
| Width | 2.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `AON3414` |
| JLCPCB | [`C177742`](https://jlcpcb.com/partdetail/C177742) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | S | passive |
| 2 | S | passive |
| 3 | S | passive |
| 4 | G | input |
| 5 | D | passive |
| 6 | D | passive |
| 7 | D | passive |
| 8 | D | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



AOS AON3414 Rev. 1.1 August 2023 pp. 1&#x2013;2. PO-00034 G package.pdf and PD-02210 A marking.pdf each p. 1, LCSC C177742 photo.jpg. See queue/301_600/evidence/572/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `transistor` |
| 3 | `dfn_3_mm_x_3_mm_8` |
| 4 | `mosfet` |
| 5 | `n_channel` |
| 6 | `enhancement_mode` |
| 7 | `30_volt` |
| 14 | `alpha_and_omega_semiconductor` |
| 15 | `aon3414` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414)



[Browse this category](../../navigation/electronic/transistor/dfn_3_mm_x_3_mm_8/mosfet/n_channel/enhancement_mode/30_volt/alpha_and_omega_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).