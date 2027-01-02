# Nordic Semiconductor nRF24L01+ 2.4 GHz SPI transceiver, QFN-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/rf/2_4_ghz_transceiver/qfn_20_ep_4x4/nordic_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9HM55S`** or the three words **veteran onion layer**.






## Drawing and model handoff

- **assembly** — Proposed reel only. Grounded board EP differs from p.65. Review solder, ground, antenna matching, VCC and 16 MHz oscillator before any board use. Never renumber pad 0 automatically.
- **board evidence** — SparkFun WRL-00705 and WRL-00691 U1 all 20 functions agree including IQR on pin 6. Both ground pad 0. RP-SMA uses 1 mm square copper, 0.50 pitch. PCB antenna ALT1 uses 2.5146 square, about 0.493 pitch.
- **dimensions** — 0.50 pitch, 0.25 &#x00D7; 0.40 nominal terminals. 0.85 nominal height, 2.60 &#x00B1;0.10 square EP.
- **land pattern** — Official 0.825 &#x00D7; 0.25 lands at &#x00B1;1.9375. Pad 21 is isolated per Nordic recommendation. Review paste and RF layout.
- **marking** — Section 13.1 fixed nRF and 24L01+ lines at pin one upper left per C2654638. Use specification case. Omit build, sample, year, week and lot.
- **model reference** — KiCad QFN20 STEP with 2.5 mm EP at lower dimensional limit. Adjust only Z to nominal 0.85. Letter layout approximate.
- **orientation** — Top view CE upper left, count down left edge. VDD_PA feeds RF matching network, DVDD decoupling only. EP is substrate ground. Leave isolated per p.65.
- **package reference** — nRF24L01P-R7 in 1500 piece reel. Saw QFN20, 4 &#x00D7; 4, matt tin. Fig.39 and Table 30.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nordic Semiconductor |
| OOMP ID | `electronic_ic_rf_2_4_ghz_transceiver_qfn_20_ep_4x4_nordic_semiconductor_nrf24l01p_r7` |
| Type | IC |
| Package / style | qfn 20 ep 4x4 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Crystal mhz | 16 |
| Interface | SPI, active low select and IRQ |
| Iref resistor kohm | 22 |
| Radio | 2.4 GHz, 250 kb/s, 1 and 2 Mb/s |
| Supply max v | 3.6 |
| Supply min v | 1.9 |





## Engineering drawings


[![Nordic Semiconductor nRF24L01+ 2.4 GHz SPI transceiver, QFN-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Max | 2.7 mm |
| Exposed Pad Min | 2.5 mm |
| Exposed Pad Nominal | 2.6 mm |
| Height | 0.85 mm |
| Length | 4.0 mm |
| Maximum Height | 0.95 mm |
| Pitch | 0.5 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NRF24L01P-R7` |
| JLCPCB | [`C2654638`](https://jlcpcb.com/partdetail/C2654638) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CE | input |
| 2 | ~{CSN} | input |
| 3 | SCK | input |
| 4 | MOSI | input |
| 5 | MISO | tri_state |
| 6 | ~{IRQ} | output |
| 7 | VDD | power_in |
| 8 | VSS | power_in |
| 9 | XC2 | output |
| 10 | XC1 | input |
| 11 | VDD_PA | power_out |
| 12 | ANT1 | passive |
| 13 | ANT2 | passive |
| 14 | VSS | power_in |
| 15 | VDD | power_in |
| 16 | IREF | input |
| 17 | VSS | power_in |
| 18 | VDD | power_in |
| 19 | DVDD | power_out |
| 20 | VSS | power_in |
| 21 | EP | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Nordic nRF24L01+ Product Specification v1.0 pp.10&#x2013;11, 65, 71&#x2013;73 and listing C2654638. Both SparkFun READMEs identify the plus version. Check EP before substitution.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_rf_2_4_ghz_transceiver_qfn_20_ep_4x4_nordic_semiconductor_nrf24l01p_r7)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `rf` |
| 4 | `2_4_ghz_transceiver` |
| 5 | `qfn_20_ep_4x4` |
| 14 | `nordic_semiconductor` |
| 15 | `nrf24l01p_r7` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_rf_2_4_ghz_transceiver_qfn_20_ep_4x4_nordic_semiconductor_nrf24l01p_r7.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_rf_2_4_ghz_transceiver_qfn_20_ep_4x4_nordic_semiconductor_nrf24l01p_r7.kicad_mod) |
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
| **Qfn-20-1ep 4x4mm p0.5mm ep2.5x2.5mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-20-1EP_4x4mm_P0.5mm_EP2.5x2.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_rf_2_4_ghz_transceiver_qfn_20_ep_4x4_nordic_semiconductor_nrf24l01p_r7)



[Browse this category](../../navigation/electronic/ic/rf/2_4_ghz_transceiver/qfn_20_ep_4x4/nordic_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).