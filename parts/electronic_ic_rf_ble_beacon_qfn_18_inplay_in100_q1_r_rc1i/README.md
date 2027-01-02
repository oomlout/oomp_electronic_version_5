# InPlay IN100-Q1-R-RC1I NanoBeacon BLE transmitter, QFN-18

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/rf/ble_beacon/qfn_18/inplay/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3G00VF`** or the three words **flame decline winner**.






## Drawing and model handoff

- **assembly** — Ground the paddle. Verify crystal, RF network, antenna clearance, CHIP_EN and programming conditions. No programming implied.
- **board evidence** — Rank 124. Both designs power 13 and 17 from VCC. Pins 14 and 15 open, RF on 16, GPIO0 RX and GPIO1 TX. Check the actual assembly thickness and programmed profile.
- **dimensions** — 3 &#x00D7; 3 &#x00D7; 0.75 mm, lead width 0.20 mm and length 0.35 mm. Two distinct pitches 0.40 and 0.50 mm.
- **land pattern** — Both guide patterns use 0.50 &#x00D7; 0.20 mm lands at 2.80 mm opposing row spacing. Pad 19 is 1.50 &#x00D7; 1.70 mm. Check thermal via and paste design.
- **marking** — IN100 per table 21 and QFN18 figure 26. Omit YWWXX and factory code. Centred as an illustration.
- **model reference** — Nominal QFN envelope, 7/2/7/2 leads with 1.50 &#x00D7; 1.70 mm underside metal. Mould, index and lettering illustrative.
- **orientation** — Rotate the top outline in figure 22 clockwise for XO_N upper left, as on both guide boards.
- **package reference** — Q1 RC1I, 0.75 mm thick grade. Do not use the 0.55 mm YC1I sheet or DFN-8.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | InPlay |
| OOMP ID | `electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i` |
| Type | IC |
| Package / style | qfn 18 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 19 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Configuration | Review eFuse settings and programming supply separately |
| Radio | 2.4 GHz BLE transmitter, external matching network |
| Supply | 1.1 to 3.6 V on VCC |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![InPlay IN100-Q1-R-RC1I NanoBeacon BLE transmitter, QFN-18 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.75 mm |
| Lead Pitch | 0.4 mm |
| Length | 3 mm |
| Secondary Pitch | 0.5 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `IN100-Q1-R-RC1I` |
| JLCPCB | [`C6062024`](https://jlcpcb.com/partdetail/C6062024) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | XO_N | passive |
| 2 | XO_P | passive |
| 3 | MGPIO7 | bidirectional |
| 4 | MGPIO6 | bidirectional |
| 5 | MGPIO5 | bidirectional |
| 6 | SW0 | passive |
| 7 | SW1 | passive |
| 8 | GPIO0 | bidirectional |
| 9 | GPIO1 | bidirectional |
| 10 | GPIO2 | bidirectional |
| 11 | GPIO3 | bidirectional |
| 12 | MGPIO4 | bidirectional |
| 13 | VDDQ | power_in |
| 14 | RTC_XO_P | passive |
| 15 | RTC_XO_N | passive |
| 16 | RF_TX | output |
| 17 | VCC | power_in |
| 18 | CHIP_EN | input |
| 19 | EP | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



InPlay N1EDOC-DS-IN100-EN-V1.3. PDF pp. 12&#x2013;13 pins, p. 43 figure 22 RC1I outline, p. 47 figure 26 marking, p. 48 order.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `rf` |
| 4 | `ble_beacon` |
| 5 | `qfn_18` |
| 14 | `inplay` |
| 15 | `in100_q1_r_rc1i` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_rf_ble_beacon_qfn_18_inplay_in100_q1_r_rc1i)



[Browse this category](../../navigation/electronic/ic/rf/ble_beacon/qfn_18/inplay/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).