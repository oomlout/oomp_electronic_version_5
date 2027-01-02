# BlueCreation BC127 Bluetooth 4.0 Class 2 audio module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth/audio/bluecreation/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9ED59I`** or the three words **valley blur hello**.






## Drawing and model handoff

- **assembly** — Confirm module and Melody firmware revision, USB power on pin 34 before use, charger and battery limits, and differential audio. Place by right corner. Remove ground under and beyond antenna on every layer. Single reflow only per p. 8. Verify radio approvals for final product.
- **board evidence** — SparkFun BC127 Breakout U1. All 51 centres and functions correspond to p. 4 and pp. 7&#x2013;8. VCHG30 VIN, VBAT32 V_BAT, VDD_PADS33 at 3.3 V, 3V3_USB34 open despite USB_N/P routed. Original BC127_XTRA_PASTE does not authorize excess paste on a new stencil.
- **dimensions** — 11.80 &#x00D7; 18.00 mm, height 3.20 mm. 21 terminals left, 13 bottom, 17 right at 0.80 mm pitch. Upper right antenna area 8.00 &#x00D7; 3.75 mm.
- **land pattern** — Page 4 lands 1.00 &#x00D7; 0.60, side centres at &#x00B1;5.80 mm, bottom at +8.90 mm, 50 &#x00B5;m mask expansion. Keepout covers outer layers under the antenna. Extend through all inner layers and to PCB edges per p. 5.
- **marking** — BC127 on the blue substrate near pin 1 per photo p. 16. Draw fixed code as substrate geometry, omit V2 revision and any compliance label. Shield has no text in this photo.
- **model reference** — Nominal 11.8 &#x00D7; 18 &#x00D7; 3.2 mm envelope. Approximate shield and chip antenna proportions, passive positions, colours and gold contact relief based on p. 16. Code on substrate only.
- **orientation** — Top view p. 4. GND pad 1 near upper left. Count down left then across bottom and up right to pad 51. Chip antenna upper right per p. 16.
- **package reference** — BlueCreation BC127 datasheet. Features and ratings pp. 1&#x2013;3, module footprint and placement pp. 4&#x2013;5, audio and pin functions pp. 6&#x2013;8, order p. 15, product photo p. 16.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | BlueCreation |
| OOMP ID | `electronic_module_bluetooth_audio_bluecreation_bc127` |
| Type | Module |
| Package / style | bluetooth |
| Outline | 11.8 &#x00D7; 18.0 mm |
| Documented pins | 51 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Frequency | 2402 to 2480 MHz |
| Interface | Bluetooth 4.0 Class 2, UART, USB, PCM, I&#x00B2;S, SPI |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply voltage | 3.3 to 4.7 V DC per module specification |
| Typical current | 15 mA music streaming |





## Engineering drawings


[![BlueCreation BC127 Bluetooth 4.0 Class 2 audio module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Keepout Depth | 3.75 mm |
| Antenna Keepout Width | 8.0 mm |
| Height | 3.2 mm |
| Lead Pitch | 0.8 mm |
| Length | 11.8 mm |
| Width | 18.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `BC127` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | power_in |
| 3 | GND | power_in |
| 4 | GND | power_in |
| 5 | PIO_6 | bidirectional |
| 6 | PIO_7 | bidirectional |
| 7 | CAP_SENSE_1 | input |
| 8 | CAP_SENSE_4 | input |
| 9 | CAP_SENSE_3 | input |
| 10 | CAP_SENSE_2 | input |
| 11 | GND | power_in |
| 12 | AIO_1 | bidirectional |
| 13 | SPKR_LN | output |
| 14 | SPKR_LP | output |
| 15 | SPKR_RN | output |
| 16 | SPKR_RP | output |
| 17 | MIC_BIAS_A | input |
| 18 | MIC_RN | input |
| 19 | MIC_RP | input |
| 20 | MIC_LN | input |
| 21 | MIC_LP | input |
| 22 | GND | power_in |
| 23 | PIO_0 | bidirectional |
| 24 | PIO_1 | bidirectional |
| 25 | PIO_5 | bidirectional |
| 26 | PIO_4 | bidirectional |
| 27 | GND | power_in |
| 28 | VREGEN | input |
| 29 | CHG_EXT | input |
| 30 | VCHG | power_in |
| 31 | VBAT_SENSE | input |
| 32 | VBAT | power_in |
| 33 | VDD_PADS | power_in |
| 34 | 3V3_USB | power_in |
| 35 | USB_N | bidirectional |
| 36 | USB_P | bidirectional |
| 37 | LED_0 | open_collector |
| 38 | LED_1 | open_collector |
| 39 | LED_2 | open_collector |
| 40 | UART_CTS | bidirectional |
| 41 | UART_TX | bidirectional |
| 42 | UART_RX | bidirectional |
| 43 | UART_RTS | bidirectional |
| 44 | ~{RST} | input |
| 45 | SPI_~{PCM} | input |
| 46 | PCM_SYNC/CSB | bidirectional |
| 47 | PCM_CLK/CLK | bidirectional |
| 48 | PCM_OUT/MISO | output |
| 49 | PCM_IN/MOSI | input |
| 50 | PIO_2 | bidirectional |
| 51 | PIO_3 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/understanding-the-bc127-bluetooth-module/all)



BlueCreation BC127 datasheet. Features and ratings pp. 1&#x2013;3, module footprint and placement pp. 4&#x2013;5, audio and pin functions pp. 6&#x2013;8, order p. 15, product photo p. 16.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_audio_bluecreation_bc127)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth` |
| 4 | `audio` |
| 14 | `bluecreation` |
| 15 | `bc127` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_audio_bluecreation_bc127.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_audio_bluecreation_bc127.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_audio_bluecreation_bc127)



[Browse this category](../../navigation/electronic/module/bluetooth/audio/bluecreation/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).