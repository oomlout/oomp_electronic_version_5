# NXP SC16IS750IBS,128 I2C or SPI to UART bridge with 8 GPIO HVQFN-24

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/i2c_spi_to_uart/hvqfn_24/nxp/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2Z8XLG`** or the three words **era sound electric**.






## Drawing and model handoff

- **assembly** — Use revised layout with pad 25 soldered to ground and thermal vias per p. 10. Review via fill and stencil. Do not copy the host centre omission.
- **board evidence** — SparkFun WiFly Shield U3. Pin 5 and 10 grounded for SPI. 21 RTS to CTS and 22 CTS to RTS cross the UART. VDD 3.3 V. Legacy 24-pad board omits VSS pad 25.
- **dimensions** — 4 &#x00B1;0.1 square, 0.85 nominal and 1.0 maximum height. Exposed pad 2.45&#x2013;2.75 square.
- **land pattern** — KiCad 0.875 &#x00D7; 0.25 on 3.875 centres with 2.6 VSS land and thermal vias. Host 0.8 &#x00D7; 0.30 on 4 centres has no centre land.
- **marking** — LCSC C2651891 front photograph shows S750 to right of vertical logo. Omit logo and two production codes. PDF p. 50 establishes geometry only.
- **model reference** — KiCad 4 mm QFN with matching 2.6 paddle, scaled vertically to 0.85 mm. Lettering and terminal detail illustrative.
- **orientation** — Pin 1 upper left, counterclockwise top view.
- **package reference** — SC16IS750IBS SOT616-3. Suffix ,128 selected for catalogue. Host has no packing information.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | NXP |
| OOMP ID | `electronic_ic_interface_i2c_spi_to_uart_hvqfn_24_nxp_sc16is750ibs_128` |
| Type | IC |
| Package / style | hvqfn 24 |
| Outline | 4.0 &#x00D7; 4.0 mm |
| Documented pins | 25 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Fifo | 64 bytes each TX and RX |
| Gpio | 8 |
| Supply | 2.5 or 3.3 V nominal |
| Uart | Up to 5 Mbit/s |





## Engineering drawings


[![NXP SC16IS750IBS,128 I2C or SPI to UART bridge with 8 GPIO HVQFN-24 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 2.6 mm |
| Exposed Pad Width | 2.6 mm |
| Height | 0.85 mm |
| Lead Pitch | 0.5 mm |
| Length | 4.0 mm |
| Maximum Height | 1.0 mm |
| Width | 4.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SC16IS750IBS,128` |
| JLCPCB | [`C2651891`](https://jlcpcb.com/partdetail/C2651891) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | ~RESET | input |
| 2 | XTAL1 | input |
| 3 | XTAL2 | output |
| 4 | VDD | power_in |
| 5 | I2C/~SPI | input |
| 6 | A0/~CS | input |
| 7 | A1/SI | input |
| 8 | NC/SO | output |
| 9 | SCL/SCLK | input |
| 10 | SDA/VSS | bidirectional |
| 11 | ~IRQ | open_collector |
| 12 | GPIO0 | bidirectional |
| 13 | GPIO1 | bidirectional |
| 14 | GPIO2 | bidirectional |
| 15 | GPIO3 | bidirectional |
| 16 | VSS | power_in |
| 17 | GPIO4/~DSR | bidirectional |
| 18 | GPIO5/~DTR | bidirectional |
| 19 | GPIO6/~CD | bidirectional |
| 20 | GPIO7/~RI | bidirectional |
| 21 | ~RTS | output |
| 22 | ~CTS | input |
| 23 | TX | output |
| 24 | RX | input |
| 25 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



NXP SC16IS740/750/760 Rev. 7.1 pp. 1&#x2013;3, 8&#x2013;10, 50. Exact ordering suffix and top photo from LCSC C2651891 archived at queue/301_600/evidence/548/photo.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_i2c_spi_to_uart_hvqfn_24_nxp_sc16is750ibs_128)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `i2c_spi_to_uart` |
| 5 | `hvqfn_24` |
| 14 | `nxp` |
| 15 | `sc16is750ibs_128` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_i2c_spi_to_uart_hvqfn_24_nxp_sc16is750ibs_128.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_i2c_spi_to_uart_hvqfn_24_nxp_sc16is750ibs_128.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_i2c_spi_to_uart_hvqfn_24_nxp_sc16is750ibs_128)



[Browse this category](../../navigation/electronic/ic/interface/i2c_spi_to_uart/hvqfn_24/nxp/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).