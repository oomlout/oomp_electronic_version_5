# Nordic nRF24LU1P-F32Q32-T 2.4 GHz USB transceiver SoC, 32 kB QFN-32

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/rf/2_4_ghz_transceiver_usb_32_kb/qfn_32_ep_5x5/nordic_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4WXWES`** or the three words **law rude pond**.






## Drawing and model handoff

- **assembly** — Hold assembly. Confirm actual plus silicon and memory marking. Check 2.50 square legacy centre pad against 3.30 nominal paddle, keep unconnected per p. 177. Verify only one supply mode, PROG pull-down, VDD bypass, crystal and RF match.
- **board evidence** — U2 on sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1. Eagle U2 called NRF24LU1 in SparkFun WRL-09034. Original upstream README explicitly specifies nRF24LU1+ and 32 kB flash. QFN32 0.50 pitch. VBUS 2, D+/- 4/5, PROG 7, reset 8, PA 20 and ANT1/2 21/22. All VDD pins to VCC and seven VSS pins to GND. Centre P$33 unconnected and 2.50 square.
- **dimensions** — P. 180 nominal 5.0 by 5.0 by 0.85, EP 3.30 and pin pitch 0.50. Use KiCad QFN32 display geometry. Index at pin 1.
- **land pattern** — KiCad QFN32 5 &#x00D7; 5, 0.50 pitch. P. 180 EP 3.20&#x2013;3.40 vs legacy 2.50 pad. No thermal vias or net on EP. Check paste area, VSS grounding and RF match.
- **marking** — P. 181 F32 fixed nRF over 24LU1P. Omit build, optional X, week, year and wafer lot fields. Font and placement illustrative.
- **model reference** — P. 180 nominal 5.0 by 5.0 by 0.85, EP 3.30 and pin pitch 0.50. Use KiCad QFN32 display geometry. Index at pin 1.
- **orientation** — Top dot by pin 1 VDD. Counterclockwise perimeter. Exposed paddle assigned CAD 33 is internally substrate ground but leave electrically unconnected on the PCB per pp. 15 and 177.
- **package reference** — QFN 32 EP 5X5


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nordic Semiconductor |
| OOMP ID | `electronic_ic_rf_2_4_ghz_transceiver_usb_32_kb_qfn_32_ep_5x5_nordic_semiconductor_nrf24lu1p_f32q32_t` |
| Type | IC |
| Package / style | qfn 32 ep 5x5 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 33 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | USB D+ pin 4 and D- pin 5. External ESD protection recommended. PROG pull-down required. |
| Memory | 32 kB flash |
| Radio | Balanced antenna. Maintain DC path to VDD_PA through matching circuit. Check layout against pp. 176&#x2013;179. |
| Supply voltage | VBUS 4.0&#x2013;5.25 V with on-chip regulator or external VDD 3.05&#x2013;3.50 V with VBUS open. Tie and bypass all VDD pins externally. |
| Temperature | -40 to +85 &#x00B0;C |





## Engineering drawings


[![Nordic nRF24LU1P-F32Q32-T 2.4 GHz USB transceiver SoC, 32 kB QFN-32 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 3.3 mm |
| Exposed Pad Width | 3.3 mm |
| Height | 0.85 mm |
| Lead Length | 0.4 mm |
| Lead Pitch | 0.5 mm |
| Lead Width | 0.23 mm |
| Length | 5.0 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `nRF24LU1P-F32Q32-T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | VBUS | power_in |
| 3 | VDD | power_in |
| 4 | D+ | bidirectional |
| 5 | D- | bidirectional |
| 6 | VSS | power_in |
| 7 | PROG | input |
| 8 | ~{RESET} | input |
| 9 | VDD | power_in |
| 10 | P0.0 | bidirectional |
| 11 | P0.1 | bidirectional |
| 12 | VSS | power_in |
| 13 | P0.2 | bidirectional |
| 14 | P0.3 | bidirectional |
| 15 | P0.4 | bidirectional |
| 16 | P0.5 | bidirectional |
| 17 | VSS | power_in |
| 18 | VSS | power_in |
| 19 | VDD | power_in |
| 20 | VDD_PA | power_out |
| 21 | ANT1 | bidirectional |
| 22 | ANT2 | bidirectional |
| 23 | VSS | power_in |
| 24 | VDD | power_in |
| 25 | IREF | input |
| 26 | VSS | power_in |
| 27 | VDD | power_in |
| 28 | DEC1 | power_out |
| 29 | DEC2 | power_out |
| 30 | VSS | power_in |
| 31 | XC2 | input |
| 32 | XC1 | input |
| 33 | EP | no_connect |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.co.uk/en/products/detail/nordic-semiconductor-asa/NRF24LU1P-F32Q32-T/4626386)



Nordic nRF24LU1+ Product Specification rev. 1.1, pp. 14&#x2013;16, 18, 176&#x2013;182. F32Q32-T is the 32 kB tray option.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_rf_2_4_ghz_transceiver_usb_32_kb_qfn_32_ep_5x5_nordic_semiconductor_nrf24lu1p_f32q32_t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `rf` |
| 4 | `2_4_ghz_transceiver_usb_32_kb` |
| 5 | `qfn_32_ep_5x5` |
| 14 | `nordic_semiconductor` |
| 15 | `nrf24lu1p_f32q32_t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_rf_2_4_ghz_transceiver_usb_32_kb_qfn_32_ep_5x5_nordic_semiconductor_nrf24lu1p_f32q32_t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_rf_2_4_ghz_transceiver_usb_32_kb_qfn_32_ep_5x5_nordic_semiconductor_nrf24lu1p_f32q32_t.kicad_mod) |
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
| **Qfn-32-1ep 5x5mm p0.5mm ep3.3x3.3mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-32-1EP_5x5mm_P0.5mm_EP3.3x3.3mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_rf_2_4_ghz_transceiver_usb_32_kb_qfn_32_ep_5x5_nordic_semiconductor_nrf24lu1p_f32q32_t)



[Browse this category](../../navigation/electronic/ic/rf/2_4_ghz_transceiver_usb_32_kb/qfn_32_ep_5x5/nordic_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).