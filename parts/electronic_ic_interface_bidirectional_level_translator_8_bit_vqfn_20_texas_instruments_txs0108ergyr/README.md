# Texas Instruments TXS0108ERGYR 8-bit bidirectional level translator, RGY VQFN-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/bidirectional_level_translator_8_bit/vqfn_20/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`747CJG`** or the three words **reopen civil stamp**.






## Drawing and model handoff

- **assembly** — Verify exact reel, paste and rail voltages. Use OE pull-down for power-up isolation and check loads and external pull-ups. Keep pin 11 grounded separately.
- **board evidence** — SparkFun 8 Channel Level Shifter TXS0108E U1 IC-14343. A1&#x2013;8 and B1&#x2013;8 named one-to-one. 2 VCCA, 19 VCCB, 10 OE, 11 GND. EPAD on GND maps to 21.
- **dimensions** — 3.5 &#x00D7; 4.5, 1 maximum height, pitch 0.50 on long sides. Short side pitch 1.50. KiCad STEP height 0.92.
- **land pattern** — KiCad 0.60 &#x00D7; 0.24 at &#x00B1;1.65 and &#x00B1;2.15. Source rotated gives 0.70 &#x00D7; 0.28 at &#x00B1;1.80 and &#x00B1;2.30. Both have 2.05 &#x00D7; 3.05 EP. No detailed RGY land drawing in this revision.
- **marking** — YF08E per TI p. 24 and C90706 image. Dot lower left before clockwise rotation. Omit logo and lot information.
- **model reference** — Reuse reviewed RGY20 geometry, checked against KiCad RGY STEP and generic view p. 32. EP shape, ink and offsets illustrative.
- **orientation** — Rotate fig. 4-5 clockwise for KiCad. 1 A1 on short upper edge toward left, 2 VCCA on left edge, 20 B1 upper right. EP 21 grounded or open.
- **package reference** — 20-pin RGY VQFN, 3000-piece reel per TI p. 24. Different pad arrangement from RKS.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr` |
| Type | IC |
| Package / style | vqfn 20 |
| Outline | 3.5 &#x00D7; 4.5 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Enable | OE low makes both ports high impedance. OE high enables bidirectional translation. VIH &#x2265;0.65 VCCA and VIL &#x2264;0.35 VCCA. |
| Levels | See p. 6. Low &#x2264;0.15 V. High &#x2265;local supply minus 0.4 V, tightened to minus 0.2 V for A at 1.4&#x2013;1.95 V. |
| Rates | Up to 110 Mbit/s push-pull, 1.2 Mbit/s open-drain |
| Supply voltage | VCCA 1.4&#x2013;3.6 V, VCCB 1.65&#x2013;5.5 V, VCCA &#x2264; VCCB |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Texas Instruments TXS0108ERGYR 8-bit bidirectional level translator, RGY VQFN-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.05 mm |
| Exposed Pad Width | 2.05 mm |
| Height | 0.92 mm |
| Lead Pitch | 0.5 mm |
| Length | 3.5 mm |
| Maximum Height | 1.0 mm |
| Width | 4.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TXS0108ERGYR` |
| JLCPCB | [`C90706`](https://jlcpcb.com/partdetail/C90706) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | A1 | bidirectional |
| 2 | VCCA | power_in |
| 3 | A2 | bidirectional |
| 4 | A3 | bidirectional |
| 5 | A4 | bidirectional |
| 6 | A5 | bidirectional |
| 7 | A6 | bidirectional |
| 8 | A7 | bidirectional |
| 9 | A8 | bidirectional |
| 10 | OE | input |
| 11 | GND | power_in |
| 12 | B8 | bidirectional |
| 13 | B7 | bidirectional |
| 14 | B6 | bidirectional |
| 15 | B5 | bidirectional |
| 16 | B4 | bidirectional |
| 17 | B3 | bidirectional |
| 18 | B2 | bidirectional |
| 19 | VCCB | power_in |
| 20 | B1 | bidirectional |
| 21 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SCES642L pp. 1, 3&#x2013;4, 6, 24, 32 and C90706 photograph. Board identifies TXS0108E. RGY selected by 2+8+2+8 topology. Tape and reel proposed.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `bidirectional_level_translator_8_bit` |
| 5 | `vqfn_20` |
| 14 | `texas_instruments` |
| 15 | `txs0108ergyr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr.kicad_mod) |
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
| **Texas rgy r-pvqfn-n20 ep2.05x3.05mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/Texas_RGY_R-PVQFN-N20_EP2.05x3.05mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_bidirectional_level_translator_8_bit_vqfn_20_texas_instruments_txs0108ergyr)



[Browse this category](../../navigation/electronic/ic/interface/bidirectional_level_translator_8_bit/vqfn_20/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).