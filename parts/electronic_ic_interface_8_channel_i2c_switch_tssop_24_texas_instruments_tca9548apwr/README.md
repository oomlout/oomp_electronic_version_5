# Texas Instruments TCA9548APWR eight-channel I&#x00B2;C switch with reset, TSSOP-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/8_channel_i2c_switch/tssop_24/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5ZQ9FM`** or the three words **office pitch write**.






## Drawing and model handoff

- **assembly** — Verify actual fitted IC and carrier before substitution. Check total pull-ups and bus capacitance for simultaneous channels. Address straps default to 0x70.
- **board evidence** — SparkFun Qwiic Mux U2 IC-13948. Board v11 and J2/J3 sharing 22/23 identify pass-through BOB-16784, whose product page specifies TCA9548A. EAGLE PCA9548A and TSSOP28 labels conflict with revision and 24 physical pads. 24 on 3.3 V, R22 pulls 3 high, R19&#x2013;21 address low.
- **dimensions** — 7.8 &#x00D7; 4.4 &#x00B1;0.1 body, span 6.4 &#x00B1;0.2. Height 1.2 max, pitch 0.65.
- **land pattern** — TI 1.50 &#x00D7; 0.45 at &#x00B1;2.90, KiCad 1.475 &#x00D7; 0.40 at &#x00B1;2.8625 and SparkFun 1.00 &#x00D7; 0.30 at &#x00B1;3.00. EAGLE pin 1 offset 0.005 mm along Y. Check toe and paste.
- **marking** — PW548A per p. 28 and C130026. Rotate clockwise from pin one lower left. Omit logo and two variable lines.
- **model reference** — KiCad TSSOP-24 nominal at 0.97 mm. Index and typeface approximate.
- **orientation** — Top fig. 4-1. 1 A0 upper left, 24 VCC upper right. 12 GND. Table 4-1 specifies bidirectional SCL and SC0&#x2013;7, unlike KiCad TCA9548APWR ERC directions. Use custom symbol.
- **package reference** — PW0024A 24-pin TSSOP. PWR reel 2000. Avoid RGE pin map.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_interface_8_channel_i2c_switch_tssop_24_texas_instruments_tca9548apwr` |
| Type | IC |
| Package / style | tssop 24 |
| Outline | 7.8 &#x00D7; 4.4 mm |
| Documented pins | 24 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Address | 0x70 through 0x77, seven-bit |
| Clock | Up to 400 kHz |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Power up | All channels off |
| Supply voltage | 1.65 to 5.5 V |





## Engineering drawings


[![Texas Instruments TCA9548APWR eight-channel I&#x00B2;C switch with reset, TSSOP-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.97 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.8 mm |
| Maximum Height | 1.2 mm |
| Overall Width Across Leads | 6.4 mm |
| Width | 4.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TCA9548APWR` |
| JLCPCB | [`C130026`](https://jlcpcb.com/partdetail/C130026) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | A0 | input |
| 2 | A1 | input |
| 3 | ~{RESET} | input |
| 4 | SD0 | bidirectional |
| 5 | SC0 | bidirectional |
| 6 | SD1 | bidirectional |
| 7 | SC1 | bidirectional |
| 8 | SD2 | bidirectional |
| 9 | SC2 | bidirectional |
| 10 | SD3 | bidirectional |
| 11 | SC3 | bidirectional |
| 12 | GND | power_in |
| 13 | SD4 | bidirectional |
| 14 | SC4 | bidirectional |
| 15 | SD5 | bidirectional |
| 16 | SC5 | bidirectional |
| 17 | SD6 | bidirectional |
| 18 | SC6 | bidirectional |
| 19 | SD7 | bidirectional |
| 20 | SC7 | bidirectional |
| 21 | A2 | input |
| 22 | SCL | bidirectional |
| 23 | SDA | bidirectional |
| 24 | VCC | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SCPS207H pp. 1, 3, 28, 36&#x2013;38. SparkFun BOB-16784 v1.1 specifies TCA9548A despite legacy EAGLE PCA9548A and TSSOP28 names. C130026 reel candidate.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_8_channel_i2c_switch_tssop_24_texas_instruments_tca9548apwr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `8_channel_i2c_switch` |
| 5 | `tssop_24` |
| 14 | `texas_instruments` |
| 15 | `tca9548apwr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_8_channel_i2c_switch_tssop_24_texas_instruments_tca9548apwr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_8_channel_i2c_switch_tssop_24_texas_instruments_tca9548apwr.kicad_mod) |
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
| **Tssop-24 4.4x7.8mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/TSSOP-24_4.4x7.8mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_8_channel_i2c_switch_tssop_24_texas_instruments_tca9548apwr)



[Browse this category](../../navigation/electronic/ic/interface/8_channel_i2c_switch/tssop_24/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).