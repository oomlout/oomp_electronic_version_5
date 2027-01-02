# Microchip MCP2222-I/REB USB to I&#x00B2;C, SPI and UART bridge with GPIO, VQFN-20

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_to_i2c_spi_uart/vqfn_20/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6HCEZY`** or the three words **plastic web seven**.






## Drawing and model handoff

- **assembly** — Ground EP. At 3.3 V supply VUSB externally. At 5 V bypass the internal regulator at VUSB. Confirm logic levels follow VDD.
- **board evidence** — Rank 188 Adafruit IC1 names MCP2222-I/REB. Pin map and peripheral pad centres agree. EP on GND mapped to pad 21. Check separate mask and paste layers on original artwork.
- **dimensions** — 3 mm square, nominal 0.85 mm high, 0.40 mm pitch. Exposed metal 1.70 mm square with pin-one chamfer.
- **land pattern** — Microchip p. 102, 0.8 &#x00D7; 0.2 mm contacts at 3.0 mm span and 1.8 mm square centre land. Engineering choice of four 0.72 mm square paste apertures on 0.88 mm centres. Review stencil and optional vias before assembly.
- **marking** — Illustrative MCP2222 from Microchip Direct MCP2222-I/REB artwork https://media.microchip.com/assets/6/9/2/6/37822b2e6bd976b158a9509775e4.xl.png . Use only the model text. Orientation illustrative. Keep the 20-pad geometry from the drawing. Section 9.2.2 covers line wrapping. Adafruit 6559-05.jpg does not establish a production legend.
- **model reference** — Microchip C04-21380 Rev A. Nominal lands and thickness, illustrative dot and edge radii.
- **orientation** — Pin 1 MOSI at upper left in top view. Numbers advance down left edge.
- **package reference** — REB industrial VQFN, tube order in Table 9-1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip Technology |
| OOMP ID | `electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb` |
| Type | IC |
| Package / style | vqfn 20 |
| Outline | 3 &#x00D7; 3 mm |
| Documented pins | 21 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bus | USB 2.0 full speed, 12 Mbit/s |
| Interfaces | SPI, UART, I&#x00B2;C and six multiplexed GPIO |
| Supply | 3.3 V or 5 V, select VUSB connection to match supply |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Microchip MCP2222-I/REB USB to I&#x00B2;C, SPI and UART bridge with GPIO, VQFN-20 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 0.85 mm |
| Lead Pitch | 0.4 mm |
| Length | 3 mm |
| Width | 3 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MCP2222-I/REB` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | MOSI | output |
| 2 | MISO | input |
| 3 | SCK | output |
| 4 | VBUS | input |
| 5 | VUSB | passive |
| 6 | DM | bidirectional |
| 7 | DP | bidirectional |
| 8 | IO2 | bidirectional |
| 9 | TX | output |
| 10 | RX | input |
| 11 | IO1 | bidirectional |
| 12 | IO0 | bidirectional |
| 13 | VDD | power_in |
| 14 | GND | power_in |
| 15 | ~RST | input |
| 16 | IO5 | bidirectional |
| 17 | IO4 | bidirectional |
| 18 | IO3 | bidirectional |
| 19 | SDA | bidirectional |
| 20 | SCL | bidirectional |
| 21 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/6559)



Microchip MCP2222 DS40002695A. Pins and supply pp. 7&#x2013;8, ordering and marking pp. 95&#x2013;96, REB drawing and PCB pp. 100&#x2013;102. Adafruit product 6559.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_to_i2c_spi_uart` |
| 5 | `vqfn_20` |
| 14 | `microchip` |
| 15 | `mcp2222_i_reb` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb)



[Browse this category](../../navigation/electronic/ic/interface/usb_to_i2c_spi_uart/vqfn_20/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).