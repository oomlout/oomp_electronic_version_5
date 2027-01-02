# Nordic Semiconductor nRF52832-QFAA-R Bluetooth LE microcontroller, 512 kB flash, QFN-48

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4f/qfn_48_ep/nordic_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7ICMVF`** or the three words **scatter roof table**.






## Drawing and model handoff

- **assembly** — Verify LDO configuration, low-frequency crystal jumpers, antenna matching and RF layout. Ground every VSS including pad 49 despite passive ERC types. Carrier not specified on board.
- **board evidence** — SparkFun nRF52832 Breakout U2 IC-13460. 13/36/48 VDD, 31/45/EP GND, 44 and 47 singletons, DEC4 C6 1 &#x00B5;F matches LDO. ANT L1 3.9 nH and C11 0.8 pF. Y1 32 MHz. P00/P01 to JP4/JP5.
- **dimensions** — 6 &#x00D7; 6 &#x00D7; 0.85 nominal, 0.80&#x2013;0.90 high, 0.4 pitch, 0.20 &#x00D7; 0.40 terminals. Ground paddle 4.6 &#x00B1;0.1 square.
- **land pattern** — KiCad 0.80 &#x00D7; 0.20 at &#x00B1;2.95, SparkFun 0.68 &#x00D7; 0.23 at &#x00B1;2.86. Same pitch, 4.60 EP. Ground paddle required. Compare stencil and via fill.
- **marking** — N52832 above QFAA with dot upper left per C77540 and figs. 165, 168. Omit hardware and production suffix, year, week and lot.
- **model reference** — Nordic fig. 163 nominal envelope. KiCad footprint specifies a STEP missing locally. Simplified flat EP and contacts, index and corner radii illustrative.
- **orientation** — Top view p. 13. Pin 1 DEC1 upper left, 12 lower left, 48 top left. Die pad EP is KiCad 49 VSS. Pin 44 NC.
- **package reference** — QF 6 mm QFN, 48 terminals plus die pad. Table 143 R reel 3000, R7 reel 1000, T tray 490. QFAB has less memory.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nordic Semiconductor |
| OOMP ID | `electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r` |
| Type | IC |
| Package / style | qfn 48 ep |
| Outline | 6.0 &#x00D7; 6.0 mm |
| Documented pins | 49 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Clock | 64 MHz Cortex-M4F |
| Flash | 512 kB |
| Radio | 2.4 GHz multiprotocol |
| Ram | 64 kB |
| Supply voltage | 1.7 to 3.6 V |





## Engineering drawings


[![Nordic Semiconductor nRF52832-QFAA-R Bluetooth LE microcontroller, 512 kB flash, QFN-48 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 4.6 mm |
| Height | 0.85 mm |
| Length | 6.0 mm |
| Pitch | 0.4 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NRF52832-QFAA-R` |
| JLCPCB | [`C77540`](https://jlcpcb.com/partdetail/C77540) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DEC1 | passive |
| 2 | P0.00/XL1 | bidirectional |
| 3 | P0.01/XL2 | bidirectional |
| 4 | P0.02/AIN0 | bidirectional |
| 5 | P0.03/AIN1 | bidirectional |
| 6 | P0.04/AIN2 | bidirectional |
| 7 | P0.05/AIN3 | bidirectional |
| 8 | P0.06 | bidirectional |
| 9 | P0.07 | bidirectional |
| 10 | P0.08 | bidirectional |
| 11 | NFC1/P0.09 | bidirectional |
| 12 | NFC2/P0.10 | bidirectional |
| 13 | VDD | power_in |
| 14 | P0.11 | bidirectional |
| 15 | P0.12 | bidirectional |
| 16 | P0.13 | bidirectional |
| 17 | P0.14 | bidirectional |
| 18 | P0.15 | bidirectional |
| 19 | P0.16 | bidirectional |
| 20 | P0.17 | bidirectional |
| 21 | P0.18/SWO | bidirectional |
| 22 | P0.19 | bidirectional |
| 23 | P0.20 | bidirectional |
| 24 | P0.21/~{RESET} | bidirectional |
| 25 | SWDCLK | input |
| 26 | SWDIO | bidirectional |
| 27 | P0.22 | bidirectional |
| 28 | P0.23 | bidirectional |
| 29 | P0.24 | bidirectional |
| 30 | ANT | passive |
| 31 | VSS | power_in |
| 32 | DEC2 | passive |
| 33 | DEC3 | passive |
| 34 | XC1 | input |
| 35 | XC2 | input |
| 36 | VDD | passive |
| 37 | P0.25 | bidirectional |
| 38 | P0.26 | bidirectional |
| 39 | P0.27 | bidirectional |
| 40 | P0.28/AIN4 | bidirectional |
| 41 | P0.29/AIN5 | bidirectional |
| 42 | P0.30/AIN6 | bidirectional |
| 43 | P0.31/AIN7 | bidirectional |
| 44 | NC | no_connect |
| 45 | VSS | passive |
| 46 | DEC4 | passive |
| 47 | DCC | power_out |
| 48 | VDD | passive |
| 49 | VSS | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Nordic nRF52832 PS v1.4 pp. 1, 13&#x2013;15, 23, 540, 542&#x2013;545. SparkFun 13990 specifies 512 kB flash and 64 kB RAM, confirming AA. LCSC C77540 for reel choice.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `arm_cortex_m4f` |
| 5 | `qfn_48_ep` |
| 14 | `nordic_semiconductor` |
| 15 | `nrf52832_qfaa_r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_arm_cortex_m4f_qfn_48_ep_nordic_semiconductor_nrf52832_qfaa_r)



[Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4f/qfn_48_ep/nordic_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).