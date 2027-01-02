# Microchip MCP25625-E/ML SPI CAN controller with transceiver, QFN-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/can_controller_transceiver/qfn_28/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1TR8DI`** or the three words **conduct liberty feel**.






## Drawing and model handoff

- **assembly** — Preserve external TxCAN to TXD and RxCAN to RXD. Check standby state, crystal load, bus termination, EP29 and local decouplers.
- **board evidence** — Rank 107. Both boards tie VDD and VIO to 3.3 V, VDDA to 5 V. They connect 4 to 16 and 5 to 10 externally. Legacy EXP is 3.70 mm grounded with no paste in that pad record. Check stencil separately.
- **dimensions** — 6 &#x00D7; 6 &#x00D7; 0.90 mm nominal, pitch 0.65 mm. Exposed pad 3.70 nominal, 3.65 to 4.20 mm limits.
- **land pattern** — KiCad 4.25 mm EP land accommodates the 4.20 mm maximum pad. Review paste coverage and ground connection with assembly house.
- **marking** — QFN marked example on p. 79. MCP25625 above E/ML. Exclude Pb-free designator, date, lot and logo.
- **model reference** — C04-105C nominal values, simplified lead tips, underside index chamfer and dot.
- **orientation** — Top view, active-low chip select at upper left. CANL on 12 and CANH on 13.
- **package reference** — ML 28 lead QFN with exposed pad 29, E extended temperature.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_interface_can_controller_transceiver_qfn_28_microchip_mcp25625_e_ml` |
| Type | IC |
| Package / style | qfn 28 |
| Outline | 6 &#x00D7; 6 mm |
| Documented pins | 29 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interface | SPI up to 10 MHz, CAN 2.0B to 1 Mb/s |
| Supply voltage | VDD and VIO 2.7 to 5.5 V |
| Temperature | -40 to 125 &#x00B0;C |
| Transceiver supply | VDDA 4.5 to 5.5 V |





## Engineering drawings


[![Microchip MCP25625-E/ML SPI CAN controller with transceiver, QFN-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad | 3.7 mm |
| Height | 0.9 mm |
| Lead Pitch | 0.65 mm |
| Length | 6 mm |
| Width | 6 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP25625-E/ML` |
| JLCPCB | [`C481365`](https://jlcpcb.com/partdetail/C481365) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~{CS} | input |
| 2 | ~{RESET} | input |
| 3 | VDD | power_in |
| 4 | TxCAN | output |
| 5 | RxCAN | input |
| 6 | CLKOUT | output |
| 7 | ~{Tx0RTS} | input |
| 8 | ~{Tx1RTS} | input |
| 9 | ~{Tx2RTS} | input |
| 10 | RXD | output |
| 11 | VIO | power_in |
| 12 | CANL | bidirectional |
| 13 | CANH | bidirectional |
| 14 | NC | no_connect |
| 15 | STBY | input |
| 16 | TXD | input |
| 17 | NC | no_connect |
| 18 | VSS | power_in |
| 19 | VDDA | power_in |
| 20 | OSC2 | output |
| 21 | OSC1 | input |
| 22 | GND | power_in |
| 23 | ~{Rx1BF} | output |
| 24 | ~{Rx0BF} | output |
| 25 | ~{INT} | output |
| 26 | SCK | input |
| 27 | SI | input |
| 28 | SO | output |
| 29 | EP | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Microchip DS20005282C. Features p. 1, table 1-1 p. 4, QFN marking p. 79, C04-105C pp. 80&#x2013;81.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_can_controller_transceiver_qfn_28_microchip_mcp25625_e_ml)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `can_controller_transceiver` |
| 5 | `qfn_28` |
| 14 | `microchip` |
| 15 | `mcp25625_e_ml` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_can_controller_transceiver_qfn_28_microchip_mcp25625_e_ml.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_can_controller_transceiver_qfn_28_microchip_mcp25625_e_ml.kicad_mod) |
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
| **Qfn-28-1ep 6x6mm p0.65mm ep4.25x4.25mm** | — | [STEP](data/kicad_models/Package_DFN_QFN.3dshapes/QFN-28-1EP_6x6mm_P0.65mm_EP4.25x4.25mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_can_controller_transceiver_qfn_28_microchip_mcp25625_e_ml)



[Browse this category](../../navigation/electronic/ic/interface/can_controller_transceiver/qfn_28/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).