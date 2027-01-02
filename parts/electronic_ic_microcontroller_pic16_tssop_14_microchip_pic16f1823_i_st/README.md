# Microchip PIC16F1823-I/ST 8-bit flash microcontroller, industrial TSSOP-14

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/microcontroller/pic16/tssop_14/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4HH5GP`** or the three words **indicate post destroy**.






## Drawing and model handoff

- **assembly** — Program the correct board firmware and configuration words. Verify UART direction at both ends and protect ICSP access to RA0, RA1 and MCLR.
- **board evidence** — Rank 90. Both SparkFun IC-11992 placements are on B.Cu with 0.3048 &#x00D7; 0.9906 lands on 5.8356 rows. Mirror for bottom. RC1 and RC0 are SDA and SCL, while UART_TX is at RX5 and UART_RX at TX6. Net names appear host-relative. Confirm APFCON selection and firmware.
- **dimensions** — Body 4.9&#x2013;5.1 &#x00D7; 4.3&#x2013;4.5 mm. 6.40 mm lead span, 1.20 maximum height and 0.65 mm pitch.
- **land pattern** — Microchip p. 412 rows 5.90 mm apart with 1.45 &#x00D7; 0.45 lands versus KiCad 5.75 mm and 1.55 &#x00D7; 0.40.
- **marking** — Microchip p. 394 gives F1823EST for extended grade. Exact industrial sample https://rs.jlcpcb.com/smt-static/inner/image/component/8821383637925216256-C194076/C194076-%E7%99%BD.jpg reads F1823IST. Omit logo, date and trace lines.
- **model reference** — KiCad TSSOP-14 at maximum height, 6.40 &#x00D7; 5.00 mm overall. Pin index and ink illustrative.
- **orientation** — VDD1 upper left and VSS14 upper right. Rotate printed code clockwise 90&#x00B0; from leads-below photograph.
- **package reference** — ST plastic TSSOP, industrial F grade device. Do not substitute LF or the 16-pad QFN pinout.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_microcontroller_pic16_tssop_14_microchip_pic16f1823_i_st` |
| Type | IC |
| Package / style | tssop 14 |
| Outline | 5.0 &#x00D7; 4.4 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Memory | 2K flash words, 128 B RAM, 256 B EEPROM |
| Peripherals | EUSART, SPI or I&#x00B2;C, eight 10-bit ADC channels |
| Supply voltage | 1.8 to 5.5 V up to 16 MHz, 2.5 to 5.5 V up to 32 MHz |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip PIC16F1823-I/ST 8-bit flash microcontroller, industrial TSSOP-14 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.2 mm |
| Lead Pitch | 0.65 mm |
| Lead Span | 6.4 mm |
| Length | 5.0 mm |
| Width | 4.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PIC16F1823-I/ST` |
| JLCPCB | [`C194076`](https://jlcpcb.com/partdetail/C194076) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | RA5/OSC1 | bidirectional |
| 3 | RA4/OSC2 | bidirectional |
| 4 | RA3/MCLR/VPP | input |
| 5 | RC5/RX | bidirectional |
| 6 | RC4/TX | bidirectional |
| 7 | RC3 | bidirectional |
| 8 | RC2 | bidirectional |
| 9 | RC1/SDA | bidirectional |
| 10 | RC0/SCL | bidirectional |
| 11 | RA2 | bidirectional |
| 12 | RA1/ICSPCLK | bidirectional |
| 13 | RA0/ICSPDAT/DACOUT | bidirectional |
| 14 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS40001413E. Allocation p. 5, supply limits p. 325, ST marking p. 394, outline pp. 410&#x2013;411, footprint p. 412, ordering p. 420.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_microcontroller_pic16_tssop_14_microchip_pic16f1823_i_st)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `microcontroller` |
| 4 | `pic16` |
| 5 | `tssop_14` |
| 14 | `microchip` |
| 15 | `pic16f1823_i_st` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_microcontroller_pic16_tssop_14_microchip_pic16f1823_i_st.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_microcontroller_pic16_tssop_14_microchip_pic16f1823_i_st.kicad_mod) |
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
| **Tssop-14 4.4x5mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/TSSOP-14_4.4x5mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_microcontroller_pic16_tssop_14_microchip_pic16f1823_i_st)



[Browse this category](../../navigation/electronic/ic/microcontroller/pic16/tssop_14/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).