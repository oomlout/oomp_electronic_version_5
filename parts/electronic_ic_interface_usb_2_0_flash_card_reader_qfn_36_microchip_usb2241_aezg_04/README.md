# Microchip SMSC USB2241-AEZG-04 USB 2.0 SD/MMC and Memory Stick controller, QFN-36

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/interface/usb_2_0_flash_card_reader/qfn_36/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`49ZMZH`** or the three words **horror aim use**.






## Drawing and model handoff

- **assembly** — Hold pending -04 specific evidence for pin 29 and bypass. Check R25, C3/C4, EEPROM configuration, plugged ground via array and stencil. No automatic assignment.
- **board evidence** — SparkFun 19217 IC1 IC-16527. 1 activity, USB 2/3, data 4/5/23/25, CLK 9, CMD 11, CD 26. Open 7/8/10/20/24. SDA/SCK to U6 27/31, CRD_PWR 21 test point, 28 GND, WP 30 R29 low, crystal 32/33, 35 R16 12k. 6/14/22/36 SDIO_VDD, reset RC. NC 12/15/16/17/19 open. Fig 4-2 NC 29 has 10k R25 pull-down on board. C3/C4 2.2 uF vs 1 uF p. 16. 5 ground vias under 4 mm EP, original leads 0.25 &#x00D7; 0.80 at 2.75 radius.
- **dimensions** — 6 mm square, 0.85 nominal height, 0.50 pitch, 4.10 EP, 0.02 standoff. Drawing 36QFN-4106-6x6.
- **land pattern** — P. 38. 4.70 inner copper gap, 0.28 &#x00D7; 0.90 lands. 4.80 paste gap, 0.23 &#x00D7; 0.82. Option 2 plugged vias, 16 proposed 0.75 windows on 1.0 pitch. Place 3 &#x00D7; 3 ground vias on board per p. 16.
- **marking** — USB2241-04 per SparkFun 19217 photograph https://cdn.sparkfun.com/assets/learn_tutorials/2/2/5/5/19217-SparkFun_Thing_Plus_Dual-Port_Logging_Shield-USB2241-1.jpg . Omit SMSC logo, compliance, country and trace lines.
- **model reference** — Nominal QFN from p. 37. Custom geometry for 4.10 mm pad, mould fillet and terminal side exposure illustrative.
- **orientation** — Top view fig 4-2 rotated clockwise 90&#x00B0; to put 1 LED upper left. Dot lower left when text reads horizontally.
- **package reference** — AEZG QFN-36 plus ground 37. Legacy commercial tray order. Packing not proven by photograph.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04` |
| Type | IC |
| Package / style | qfn 36 |
| Outline | 6.0 &#x00D7; 6.0 mm |
| Documented pins | 37 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Bias | 12.0 k&#x03A9; &#x00B1;1% to VSS |
| Clock | 24 MHz |
| Interface | USB 2.0 high-speed mass storage, SD/MMC and MS. No xD. |
| Supply | 3.0&#x2013;3.6 V |
| Temperature | 0 to +70 &#x00B0;C commercial |





## Engineering drawings


[![Microchip SMSC USB2241-AEZG-04 USB 2.0 SD/MMC and Memory Stick controller, QFN-36 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad Length | 4.1 mm |
| Exposed Pad Width | 4.1 mm |
| Height | 0.85 mm |
| Lead Length | 0.6 mm |
| Lead Pitch | 0.5 mm |
| Lead Width | 0.25 mm |
| Length | 6.0 mm |
| Width | 6.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `USB2241-AEZG-04` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | LED | bidirectional |
| 2 | USB+ | bidirectional |
| 3 | USB- | bidirectional |
| 4 | SD_D1/MS_D5 | bidirectional |
| 5 | SD_D0/MS_D4 | bidirectional |
| 6 | VDD33 | power_in |
| 7 | SD_D7/MS_D6 | bidirectional |
| 8 | SD_D6/MS_D7 | bidirectional |
| 9 | SD_CLK/MS_BS | output |
| 10 | SD_D5/MS_D1 | bidirectional |
| 11 | SD_CMD/MS_D0 | bidirectional |
| 12 | NC | no_connect |
| 13 | VDD18 | passive |
| 14 | VDD33 | power_in |
| 15 | NC | no_connect |
| 16 | NC | no_connect |
| 17 | NC | no_connect |
| 18 | ~{RESET} | input |
| 19 | NC | no_connect |
| 20 | SD_D4/MS_D2 | bidirectional |
| 21 | CRD_PWR | bidirectional |
| 22 | VDD33 | power_in |
| 23 | SD_D3/MS_D3 | bidirectional |
| 24 | MS_INS | input |
| 25 | SD_D2 | bidirectional |
| 26 | ~{SD_CD} | input |
| 27 | RXD/SDA | bidirectional |
| 28 | TEST | input |
| 29 | NC | no_connect |
| 30 | SD_WP/MS_SCLK | bidirectional |
| 31 | TXD/SCK/MS_SKT_SEL | bidirectional |
| 32 | XTAL2 | output |
| 33 | XTAL1/CLKIN | input |
| 34 | VDD18PLL | passive |
| 35 | RBIAS | passive |
| 36 | VDDA33 | power_in |
| 37 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/USB2241)



Microchip DS00001979A pp. 8, 11, 15&#x2013;16, 32, 37&#x2013;38, 41. Family reference lists -05 and -06 examples. Older -04 confirmed on SparkFun photograph and indexed as USB2241-AEZG-04 at https://gr.mouser.com/ProductDetail/Microchip-Technology/USB2241-AEZG-04?qs=ydWXD%2B8LvLBUqK8EUNCrCw== . SMSC data brief rev 2.1 p. 2 https://ww1.microchip.com/downloads/en/DeviceDoc/224xdb.pdf uses USB2241-AEZG-XX. Check revision-specific exceptions.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `interface` |
| 4 | `usb_2_0_flash_card_reader` |
| 5 | `qfn_36` |
| 14 | `microchip` |
| 15 | `usb2241_aezg_04` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04)



[Browse this category](../../navigation/electronic/ic/interface/usb_2_0_flash_card_reader/qfn_36/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).