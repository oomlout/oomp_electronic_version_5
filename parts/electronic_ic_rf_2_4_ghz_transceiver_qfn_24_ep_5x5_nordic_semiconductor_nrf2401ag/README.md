# Nordic Semiconductor nRF2401AG 2.4 GHz GFSK transceiver, QFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/rf/2_4_ghz_transceiver/qfn_24_ep_5x5/nordic_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2LBGKG`** or the three words **draw kick dinner**.






## Drawing and model handoff

- **assembly** — Check paddle grounding and stencil separately before migrating either board. Review RF ground vias, matching network, crystal load, supply and availability of legacy parts.
- **board evidence** — SparkFun chip and trace antenna U1s agree on all numbered leads. CLK2, DR2 and DOUT2 unused. PWR_UP tied high. EAGLE MLP-24 uses 0.6096 &#x00D7; 0.3048 copper at &#x00B1;2.4008 and ground on 1 mm square pad 0.
- **dimensions** — 5 &#x00D7; 5 mm, 0.65 pitch, 0.80&#x2013;0.90 high, 3.57 &#x00B1;0.10 exposed die attach. Leads 0.3 &#x00D7; 0.4 typical.
- **land pattern** — Official pad 1 at &#x2212;2.4375,&#x2212;1.625, lands 0.825 &#x00D7; 0.25, segmented paste on 3.6 square pad 25. Nordic Table 3 does not assign a net to the paddle.
- **marking** — WRL-00152 and WRL-00153 photos show NRF over 2401AG with index upper left. Omit separate B and final trace line.
- **model reference** — Fig.3 at 0.90 max, 3.57 pad. KiCad STEP lacks face colours. Corner profile and letter placement approximate.
- **orientation** — Follow Fig.2 top view, CE upper left, count down left. DVDD decoupling output, separate VSS_PA. EP extra pad 25, passive pending layout review.
- **package reference** — Nordic NRF2401AG matt tin green punch QFN24 per Fig.3, Table 2.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nordic Semiconductor |
| OOMP ID | `electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag` |
| Type | IC |
| Package / style | qfn 24 ep 5x5 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | 3-wire synchronous, active-high CS for configuration |
| Iref resistor kohm | 22 |
| Radio | 2.4 GHz GFSK, up to 1 Mb/s, 0 dBm maximum output |
| Supply max v | 3.6 |
| Supply min v | 1.9 |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Nordic Semiconductor nRF2401AG 2.4 GHz GFSK transceiver, QFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Max | 3.67 mm |
| Exposed Pad Min | 3.47 mm |
| Exposed Pad Nominal | 3.57 mm |
| Height | 0.9 mm |
| Length | 5.0 mm |
| Maximum Height | 0.9 mm |
| Pitch | 0.65 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NRF2401AG` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CE | input |
| 2 | DR2 | output |
| 3 | CLK2 | bidirectional |
| 4 | DOUT2 | output |
| 5 | CS | input |
| 6 | DR1 | output |
| 7 | CLK1 | bidirectional |
| 8 | DATA | bidirectional |
| 9 | DVDD | power_out |
| 10 | VSS | power_in |
| 11 | XC2 | output |
| 12 | XC1 | input |
| 13 | VDD_PA | power_out |
| 14 | ANT1 | passive |
| 15 | ANT2 | passive |
| 16 | VSS_PA | power_in |
| 17 | VDD | power_in |
| 18 | VSS | power_in |
| 19 | IREF | input |
| 20 | VSS | power_in |
| 21 | VDD | power_in |
| 22 | VSS | power_in |
| 23 | PWR_UP | input |
| 24 | VDD | power_in |
| 25 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/nordic-semiconductor-asa/NRF2401AG/4691772)



Nordic nRF2401A Rev 1.0 Dec 2004 pp.1&#x2013;5, 33&#x2013;35. Lead-free NRF2401AG per Table 2 and SparkFun WRL-00152 and WRL-00153 board photos.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `rf` |
| 4 | `2_4_ghz_transceiver` |
| 5 | `qfn_24_ep_5x5` |
| 14 | `nordic_semiconductor` |
| 15 | `nrf2401ag` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag.kicad_mod) |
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
| **Qfn-24-1ep 5x5mm p0.65mm ep3.6x3.6mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-24-1EP_5x5mm_P0.65mm_EP3.6x3.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag)



[Browse this category](../../navigation/electronic/ic/rf/2_4_ghz_transceiver/qfn_24_ep_5x5/nordic_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).