# Nordic nRF52840-QIAA-R Bluetooth LE and 802.15.4 SoC, aQFN-73

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4f/aqfn_73_ep/nordic_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`64FDWO`** or the three words **ostrich grunt bulb**.






## Drawing and model handoff

- **assembly** — Review regulator mode and missing DCCH contact before board reuse. Respect antenna keepout and Nordic supply bypass routing.
- **board evidence** — Rank 265 uses P$ prefixes, no AB2 (DCCH), B19 (P1.11) or J24 (NFC2), and a smaller 3 mm square THERMPAD on GND.
- **dimensions** — 7 &#x00D7; 7 mm, 0.85 mm maximum, 4.85 mm nominal exposed pad.
- **land pattern** — Use the complete KiCad 73-contact plus EP master. Verify RF return, ground vias and paste.
- **marking** — Fig. 237 N52840 above QIAA. Omit build, hardware, week and wafer codes. Text orientation illustrative.
- **model reference** — Circular 0.25 mm contacts at the KiCad land coordinates. Simplified package edges.
- **orientation** — Index upper left per Fig. 215. Follow alphanumeric labels on staggered rows.
- **package reference** — Nordic aQFN73 QI.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Nordic Semiconductor |
| OOMP ID | `electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r` |
| Type | IC |
| Package / style | aqfn 73 ep |
| Outline | 7 &#x00D7; 7 mm |
| Documented pins | 74 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Core | 64 MHz Arm Cortex-M4F |
| Flash memory | 1 MB |
| Radio | 2.4 GHz |
| Ram | 256 KB |





## Engineering drawings


[![Nordic nRF52840-QIAA-R Bluetooth LE and 802.15.4 SoC, aQFN-73 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.85 mm |
| Lead Pitch | 0.5 mm |
| Length | 7 mm |
| Width | 7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NRF52840-QIAA-R` |
| JLCPCB | [`C190794`](https://jlcpcb.com/partdetail/C190794) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A10 | AIN5/P0.29 | bidirectional |
| A12 | AIN0/P0.02 | bidirectional |
| A14 | P1.15 | bidirectional |
| A16 | P1.13 | bidirectional |
| A18 | DEC2 | passive |
| A20 | P1.10 | bidirectional |
| A22 | VDD | passive |
| A23 | XC2 | input |
| A8 | AIN7/P0.31 | bidirectional |
| AA24 | SWDCLK | input |
| AB2 | DCCH | power_out |
| AC11 | P0.16 | bidirectional |
| AC13 | P0.18/~{RESET} | bidirectional |
| AC15 | P0.19 | bidirectional |
| AC17 | P0.21 | bidirectional |
| AC19 | P0.23 | bidirectional |
| AC21 | P0.25 | bidirectional |
| AC24 | SWDIO | bidirectional |
| AC5 | DECUSB | passive |
| AC9 | P0.14 | bidirectional |
| AD10 | P0.15 | bidirectional |
| AD12 | P0.17 | bidirectional |
| AD14 | VDD | passive |
| AD16 | P0.20 | bidirectional |
| AD18 | P0.22 | bidirectional |
| AD2 | VBUS | power_in |
| AD20 | P0.24 | bidirectional |
| AD22 | TRACEDATA0/P1.00 | bidirectional |
| AD23 | VDD | passive |
| AD4 | D- | bidirectional |
| AD6 | D+ | bidirectional |
| AD8 | P0.13 | bidirectional |
| B1 | VDD | power_in |
| B11 | AIN4/P0.28 | bidirectional |
| B13 | AIN1/P0.03 | bidirectional |
| B15 | P1.14 | bidirectional |
| B17 | P1.12 | bidirectional |
| B19 | P1.11 | bidirectional |
| B24 | XC1 | input |
| B3 | DCC | power_out |
| B5 | DEC4 | passive |
| B7 | VSS | power_in |
| B9 | AIN6/P0.30 | bidirectional |
| C1 | DEC1 | passive |
| D2 | XL1/P0.00 | bidirectional |
| D23 | DEC3 | passive |
| E24 | DEC6 | passive |
| EP | VSS | passive |
| F2 | XL2/P0.01 | bidirectional |
| F23 | VSS_PA | power_in |
| G1 | P0.26 | bidirectional |
| H2 | P0.27 | bidirectional |
| H23 | ANT | passive |
| J1 | AIN2/P0.04 | bidirectional |
| J24 | NFC2/P0.10 | bidirectional |
| K2 | AIN3/P0.05 | bidirectional |
| L1 | P0.06 | bidirectional |
| L24 | NFC1/P0.09 | bidirectional |
| M2 | TRACECLK/P0.07 | bidirectional |
| N1 | P0.08 | bidirectional |
| N24 | DEC5 | passive |
| P2 | P1.08 | bidirectional |
| P23 | P1.07 | bidirectional |
| R1 | TRACEDATA3/P1.09 | bidirectional |
| R24 | P1.06 | bidirectional |
| T2 | TRACEDATA2/P0.11 | bidirectional |
| T23 | P1.05 | bidirectional |
| U1 | TRACEDATA1/P0.12 | bidirectional |
| U24 | P1.04 | bidirectional |
| V23 | P1.03 | bidirectional |
| W1 | VDD | passive |
| W24 | P1.02 | bidirectional |
| Y2 | VDDH | power_in |
| Y23 | P1.01 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Nordic nRF52840 product specification pp. 927&#x2013;929, Fig. 215 p. 936, Fig. 237 and order codes pp. 974&#x2013;978.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `arm_cortex_m4f` |
| 5 | `aqfn_73_ep` |
| 14 | `nordic_semiconductor` |
| 15 | `nrf52840_qiaa_r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r.kicad_mod) |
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
| **Nordic aqfn-73-1ep 7x7mm p0.5mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/Nordic_AQFN-73-1EP_7x7mm_P0.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r)



[Browse this category](../../navigation/electronic/ic/microcontroller/arm_cortex_m4f/aqfn_73_ep/nordic_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).