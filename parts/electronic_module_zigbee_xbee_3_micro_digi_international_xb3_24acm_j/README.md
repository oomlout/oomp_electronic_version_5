# Digi XBee 3 Micro XB3-24ACM-J chip antenna radio module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/zigbee/xbee_3_micro/digi_international/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`TULRZG`** or the three words **best accident win**.






## Drawing and model handoff

- **assembly** — Keep antenna at board edge. Outer-layer exclusion inside module only. Extend clearance on all layers per pp. 53&#x2013;55 and keep metal away. Keep underside RF test pads isolated. Check paste, serial recovery signals, firmware and antenna option before fitting.
- **board evidence** — SparkFun XBee3 Thing Plus U1 WRL-14444/14467. All 34 P$ centres agree within 0.00004 mm. P2 3.3 V, P3/4 D13/14, P8/30 D11/D1, P13&#x2013;16 SCK/D17/MOSI/MISO. P17&#x2013;20, 22 and 33 open. WRL-15454 confirms chip antenna variant.
- **dimensions** — 0.534 &#x00D7; 0.760 inch module, pitch 0.0492 inch. Shield stack 0.087 inch. Family envelope p.25 is 0.095 inch. Display follows shield stack with lower chip antenna.
- **land pattern** — P98 micro lands 0.057 &#x00D7; 0.033 inch. Rectangular EAGLE copper and centred 1.229 &#x00D7; 0.671 paste approximation. Source left paste offset 0.071 mm outward. Review against Digi stencil advice.
- **marking** — XB3-24ACM-J visible on WRL-15454 top view. Read with antenna to left. Retain order only, omit device ID, certification marks, revision, matrix and serial.
- **model reference** — Mechanical drawing p. 35. Antenna and castellations approximate. Label rotates clockwise from horizontal with antenna north.
- **orientation** — Component side, antenna north and pin 1 on west at y &#x2212;5.84708. P11 boot mode must not be low at reset. P17&#x2013;20 and 22 reserved. P33 RF pad unused.
- **package reference** — Micro chip antenna per p. 35. Exclude PRO, RF pad and larger SMT versions.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Digi International |
| OOMP ID | `electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j` |
| Type | Module |
| Package / style | zigbee |
| Outline | 13.5636 &#x00D7; 19.304 mm |
| Documented pins | 34 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Band | 2.4 to 2.4835 GHz |
| Interfaces | UART, SPI and configurable DIO. Verify I2C and commissioning functions with installed firmware. |
| Power | 8 dBm maximum 802.15.4 at 3.3 V, non-PRO |
| Supply voltage | 2.1 to 3.6 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |





## Engineering drawings


[![Digi XBee 3 Micro XB3-24ACM-J chip antenna radio module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.2098 mm |
| Lead Pitch | 1.24968 mm |
| Length | 13.5636 mm |
| Nominal Family Height | 2.413 mm |
| Pcb Thickness | 0.7874 mm |
| Width | 19.304 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `XB3-24ACM-J` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | VCC | power_in |
| 3 | DOUT/DIO13 | bidirectional |
| 4 | DIN/~{CONFIG}/DIO14 | bidirectional |
| 5 | DIO12 | bidirectional |
| 6 | ~{RESET} | input |
| 7 | RSSI_PWM/DIO10 | bidirectional |
| 8 | PWM1/DIO11/SDA | bidirectional |
| 9 | ~{DTR}/SLEEP_RQ/DIO8 | bidirectional |
| 10 | GND | power_in |
| 11 | ~{SPI_ATTN}/BOOTMODE/DIO19 | bidirectional |
| 12 | GND | power_in |
| 13 | SPI_CLK/DIO18 | bidirectional |
| 14 | ~{SPI_SSEL}/DIO17 | bidirectional |
| 15 | SPI_MOSI/DIO16 | bidirectional |
| 16 | SPI_MISO/DIO15 | bidirectional |
| 17 | Reserved | no_connect |
| 18 | Reserved | no_connect |
| 19 | Reserved | no_connect |
| 20 | Reserved | no_connect |
| 21 | GND | power_in |
| 22 | Reserved | no_connect |
| 23 | DIO4 | bidirectional |
| 24 | ~{CTS}/DIO7 | bidirectional |
| 25 | ON/~{SLEEP}/DIO9 | bidirectional |
| 26 | ASSOCIATE/DIO5 | bidirectional |
| 27 | ~{RTS}/DIO6 | bidirectional |
| 28 | AD3/DIO3 | bidirectional |
| 29 | AD2/DIO2 | bidirectional |
| 30 | AD1/DIO1/SCL | bidirectional |
| 31 | AD0/DIO0 | bidirectional |
| 32 | GND | power_in |
| 33 | RF_UNUSED | no_connect |
| 34 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-thing-plus-xbee3-micro-chip-antenna.html)



Digi 90001543 W pp. 25&#x2013;26, 35, 42&#x2013;44, 53&#x2013;55, 79 and 98. Order printed on SparkFun WRL-15454 board. Shared XBee3 Thing Plus U1, one of two possible populations.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `zigbee` |
| 4 | `xbee_3_micro` |
| 14 | `digi_international` |
| 15 | `xb3_24acm_j` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j)



[Browse this category](../../navigation/electronic/module/zigbee/xbee_3_micro/digi_international/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).