# Microchip RN41-I/RM Bluetooth 2.1 + EDR Class 1 SPP module with chip antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth/class_1/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6LVQWI`** or the three words **power sound cram**.






## Drawing and model handoff

- **assembly** — End of life. Verify firmware, GPIO4 reset, flow control, keepouts, shield and antenna clearance before use. Leave 7-10 open. Do not assign RN41N or a firmware-specific order.
- **board evidence** — BlueSMiRF, Bluetooth Mate and RooTooth use 32 pads, RX 13, TX 14 and all four grounds. Legacy lands 1.6 x 0.8 centred on edges, bottom row offsets up to 0.1. RooTooth GPIO7 DD. Check UART orientation, voltage and straps.
- **dimensions** — Fig. 1-2 25.8 x 13.2 x 2.1 mm incl. 0.6 PCB. Table 1-3 gives 13.4 x 25.8 x 2. Allow larger clearance.
- **land pattern** — Fig. 2-1. 1.50 x 0.80 lands with 1.0 mm inboard. End row applies same extension. No 25-27. MANUAL RF AND SHIELD KEEPOUT REQUIRED. Exclude copper under antenna beyond 20.1 mm from tail and traces or vias under four diagonal 0.8 x 1.3 shield positions per pp. 8&#x2013;9.
- **marking** — RN41 on white shield label per p. 1 photograph. Omit logo and antenna text.
- **model reference** — Fig. 1-2. Castellation bore, antenna contacts, shield corner radii and label illustrative.
- **orientation** — Footprint antenna up, pin 1 at upper end of left row. Display rotated clockwise so antenna at right and pin 1 top right.
- **package reference** — 32 castellations, integral chip antenna. Omit 25-27 reserved for RN41N with external RF feed.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_module_bluetooth_class_1_microchip_rn41_i_rm` |
| Type | Module |
| Package / style | bluetooth |
| Outline | 25.8 &#x00D7; 13.2 mm |
| Documented pins | 32 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | TX 100 mA max, RX 60 mA max |
| Lifecycle | End of life per Microchip product page |
| Protocol | Bluetooth 2.1 + EDR, Class 1 SPP, UART, USB |
| Supply | 3.0 to 3.6 V, 3.3 V nominal |
| Temperature | -40 to +85 C |





## Engineering drawings


[![Microchip RN41-I/RM Bluetooth 2.1 + EDR Class 1 SPP module with chip antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.1 mm |
| Length | 25.8 mm |
| Pcb Thickness | 0.6 mm |
| Pitch | 1.2 mm |
| Width | 13.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RN41-I/RM` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | SPI_MOSI | input |
| 3 | GPIO6 | bidirectional |
| 4 | GPIO7 | bidirectional |
| 5 | ~{RESET} | input |
| 6 | SPI_CLK | input |
| 7 | PCM_CLK | no_connect |
| 8 | PCM_SYNC | no_connect |
| 9 | PCM_IN | no_connect |
| 10 | PCM_OUT | no_connect |
| 11 | VDD | power_in |
| 12 | GND | power_in |
| 13 | UART_RX | input |
| 14 | UART_TX | output |
| 15 | UART_RTS | output |
| 16 | UART_CTS | input |
| 17 | USB_D+ | bidirectional |
| 18 | USB_D- | bidirectional |
| 19 | GPIO2 | bidirectional |
| 20 | GPIO3 | bidirectional |
| 21 | GPIO5 | bidirectional |
| 22 | GPIO4 | bidirectional |
| 23 | ~{SPI_CS} | input |
| 24 | SPI_MISO | output |
| 28 | GND | power_in |
| 29 | GND | power_in |
| 30 | AIO0 | input |
| 31 | GPIO8 | bidirectional |
| 32 | GPIO9 | bidirectional |
| 33 | GPIO10 | bidirectional |
| 34 | GPIO11 | bidirectional |
| 35 | AIO1 | input |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/rn41)



Microchip RN41/RN41N DS50002280A pp. 1, 4-9, 19. Standard RN41-I/RM order with latest production firmware at time of shipment.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_class_1_microchip_rn41_i_rm)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth` |
| 4 | `class_1` |
| 14 | `microchip` |
| 15 | `rn41_i_rm` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_class_1_microchip_rn41_i_rm.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_class_1_microchip_rn41_i_rm.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_class_1_microchip_rn41_i_rm)



[Browse this category](../../navigation/electronic/module/bluetooth/class_1/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).