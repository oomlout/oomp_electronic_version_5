# Cypress CY7C65213-28PVXI USB to UART bridge, SSOP-28

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_to_uart/ssop_28/cypress_semiconductor/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5NLUGN`** or the three words **advice current room**.






## Drawing and model handoff

- **assembly** — C2 1uF at VCCD pin 17. Do not power external loads. Verify JP2 ties VCCD to VCCIO only for low-voltage mode below 2 V. Check I/O jumper, USB routing and flash configuration.
- **board evidence** — BOB-13830 U1 IC-12487. UART and USB pins match. 19 reset open allowed, 24/26 open and 25 single pad NC1. GPIO2 not necessarily TXDEN. GPIO6/7 J5 despite OSCI/OSCO names. Confirm configuration, revision and packing.
- **dimensions** — 51-85079 body 5.00&#x2013;5.60 x 10.00&#x2013;10.40, span 7.50&#x2013;8.10, height max 2.00.
- **land pattern** — KiCad 1.90 x 0.40 at 7.00 row centres. Board 1.397 x 0.348 at 7.312 pitch 0.65. Verify solder overlap.
- **marking** — https://www.sparkfun.com/sparkfun-usb-uart-serial-breakout-cy7c65213.html photo 13830-02 and hookup guide show faint legend. Exact fixed line not reliably legible. Leave lettering pending a clearer photo.
- **model reference** — KiCad SSOP 28. Scale Z to 2.00. Index size and bends illustrative.
- **orientation** — Dot upper left. SparkFun 13830-02 lettering along long axis, three lines visible.
- **package reference** — Non-A PV SSOP 210 mil. Exclude 32LTXI QFN and check configuration before substituting A.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Cypress Semiconductor |
| OOMP ID | `electronic_ic_interface_usb_to_uart_ssop_28_cypress_semiconductor_cy7c65213_28pvxi` |
| Type | IC |
| Package / style | ssop 28 |
| Outline | 7.8 &#x00D7; 10.2 mm |
| Documented pins | 28 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Grade | Industrial, Pb-free |
| Interface | USB 2.0 full speed to UART |
| Vcc | 3.15&#x2013;5.25 V |
| Vccio | 1.71&#x2013;5.5 V |





## Engineering drawings


[![Cypress CY7C65213-28PVXI USB to UART bridge, SSOP-28 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Width | 5.3 mm |
| Height | 2.0 mm |
| Lead Pitch | 0.65 mm |
| Length | 7.8 mm |
| Width | 10.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `CY7C65213-28PVXI` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | TXD | output |
| 2 | ~{DTR} | output |
| 3 | ~{RTS} | output |
| 4 | VCCIO | power_in |
| 5 | RXD | input |
| 6 | ~{RI} | input |
| 7 | GND | power_in |
| 8 | GPIO5 | bidirectional |
| 9 | ~{DSR} | input |
| 10 | ~{DCD} | input |
| 11 | ~{CTS} | input |
| 12 | GPIO4 | bidirectional |
| 13 | GPIO2 | bidirectional |
| 14 | GPIO3 | bidirectional |
| 15 | USBDP | bidirectional |
| 16 | USBDM | bidirectional |
| 17 | VCCD | power_out |
| 18 | GND | power_in |
| 19 | ~{RESET} | input |
| 20 | VCC | power_in |
| 21 | GND | power_in |
| 22 | GPIO1 | bidirectional |
| 23 | GPIO0 | bidirectional |
| 24 | NC | no_connect |
| 25 | NC | no_connect |
| 26 | DNU | no_connect |
| 27 | GPIO6 | bidirectional |
| 28 | GPIO7 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.infineon.com/part/CY7C65213-28PVXI)



Infineon / Cypress 001-81011 Rev. *P PDF pp. 13, 23&#x2013;24, tables 11 and 14 plus figure 14.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_to_uart_ssop_28_cypress_semiconductor_cy7c65213_28pvxi)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_to_uart` |
| 5 | `ssop_28` |
| 14 | `cypress_semiconductor` |
| 15 | `cy7c65213_28pvxi` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_to_uart_ssop_28_cypress_semiconductor_cy7c65213_28pvxi.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_to_uart_ssop_28_cypress_semiconductor_cy7c65213_28pvxi.kicad_mod) |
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
| **Ssop-28 5.3x10.2mm p0.65mm** | — | [STEP](data/kicad_models/Package_SO.3dshapes/SSOP-28_5.3x10.2mm_P0.65mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_to_uart_ssop_28_cypress_semiconductor_cy7c65213_28pvxi)



[Browse this category](../../navigation/electronic/ic/interface/usb_to_uart/ssop_28/cypress_semiconductor/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).