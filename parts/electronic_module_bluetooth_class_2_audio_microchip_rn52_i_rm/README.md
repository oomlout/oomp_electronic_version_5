# Microchip RN52-I/RM Bluetooth 3.0 Class 2 stereo audio module with PCB antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth/class_2/audio/microchip/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5MU5XO`** or the three words **motor defy front**.






## Drawing and model handoff

- **assembly** — Hold assembly. Check all RF grounds, keepout, audio routing and firmware before selecting the module. Reconcile renumbering, stencil and ground plane exclusion at 21.4. Confirm 31 mm enclosure clearance. One reflow pass only.
- **board evidence** — SparkFun U1 BLUETOOTH-RN-52 has 40 numbered lands and ten ground contacts including RFG1&#x2013;6. VDD 20 at 3.3 V, USB 11/12, UART 13&#x2013;16 and PWREN 19. The original SparkFun-RF library has no suffix. Do not map by number. EAGLE signals 1&#x2013;16 become 2&#x2013;17, 17&#x2013;24 become 19&#x2013;26 and 25&#x2013;40 become 28&#x2013;43. G1&#x2013;4 become 1,18,27,44. RFG1&#x2013;6 become 50&#x2013;45. AIC0 maps to AIO0. Board side lands are 1.2 long at &#x00B1;6.6 and RF ground lands 1.2 long. Figure 1-2 calls for 1.6 at &#x00B1;6.75 and 1.0 RF length.
- **dimensions** — 13.5 &#x00D7; 26 &#x00D7; 2.7. PCB 0.8 thick, antenna section 4.6. Left and right columns on 1.2 pitch, bottom row centre eight terminals on 1.2 pitch with 1.7 end spacing, six RF grounds on 1.4 pitch.
- **land pattern** — Figure 1-2. 44 rectangular 1.6 &#x00D7; 0.8 edge lands, 6 oval 0.8 &#x00D7; 1 RF ground lands. Outer copper exclusion on antenna end begins just beyond side lands. Clear internal layers manually, host ground plane edge at 21.4 from base and 31 metal clearance per p. 13.
- **marking** — No fixed shield legend verified. Omit text.
- **model reference** — DS70005120A Figure 1-1. Shield corner radii, antenna trace, plating and colours illustrative.
- **orientation** — Top view, antenna above. Pin 1 ground at upper left. 18&#x2013;27 bottom left to right and 28&#x2013;44 right side bottom to top. RF grounds 45&#x2013;50 from right to left.
- **package reference** — DS70005120A Figures 1-1 to 1-3 and Figure 2-1.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Microchip |
| OOMP ID | `electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm` |
| Type | Module |
| Package / style | bluetooth |
| Outline | 26 &#x00D7; 13.5 mm |
| Documented pins | 50 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interfaces | UART, USB, PCM, I&#x00B2;S, S/PDIF, differential speaker and microphone |
| Pin notes | Use Table 1-4 AIO0 for pin 4 despite Figure 1-3 AIO3. PCM clock 26 is an output per Direction, &#x00A7;1.1.1 and Figure 1-4 despite I/O type column. LEDs 32&#x2013;33 open drain. |
| Profiles | Standard application A2DP/AVRCP/SPP |
| Radio | Bluetooth 3.0 Class 2, 2.4&#x2013;2.48 GHz, 4 dBm |
| Supply voltage v | 3.0&#x2013;3.6 |
| Temperature c | &#x2212;40 to +85 |
| Working current ma typ | 30 |





## Engineering drawings


[![Microchip RN52-I/RM Bluetooth 3.0 Class 2 stereo audio module with PCB antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

RN52-I/RM standard firmware proposed from Table 5-1. Historical board order and firmware unknown.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Depth | 4.6 mm |
| Height | 2.7 mm |
| Length | 26 mm |
| Pcb Thickness | 0.8 mm |
| Side Pitch | 1.2 mm |
| Width | 13.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RN52-I/RM` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GPIO3 | input |
| 3 | GPIO2 | output |
| 4 | AIO0 | bidirectional |
| 5 | GPIO4 | input |
| 6 | GPIO5 | bidirectional |
| 7 | GPIO12 | bidirectional |
| 8 | GPIO13 | bidirectional |
| 9 | GPIO11 | bidirectional |
| 10 | GPIO10 | bidirectional |
| 11 | GPIO9 | input |
| 12 | USBD- | bidirectional |
| 13 | USBD+ | bidirectional |
| 14 | UART_RTS | output |
| 15 | UART_CTS | input |
| 16 | UART_TX | output |
| 17 | UART_RX | input |
| 18 | GND | power_in |
| 19 | GPIO7 | bidirectional |
| 20 | GPIO6 | bidirectional |
| 21 | PWREN | input |
| 22 | VDD | power_in |
| 23 | PCM_IN | input |
| 24 | PCM_OUT | output |
| 25 | PCM_SYNC | output |
| 26 | PCM_CLK | output |
| 27 | GND | power_in |
| 28 | SPI_SS | input |
| 29 | SPI_MISO | output |
| 30 | SPI_CLK | input |
| 31 | SPI_MOSI | input |
| 32 | LED1 | open_collector |
| 33 | LED0 | open_collector |
| 34 | MIC_BIAS | output |
| 35 | MIC_L+ | input |
| 36 | MIC_R+ | input |
| 37 | MIC_L- | input |
| 38 | MIC_R- | input |
| 39 | AGND | power_in |
| 40 | SPK_R- | output |
| 41 | SPK_L- | output |
| 42 | SPK_R+ | output |
| 43 | SPK_L+ | output |
| 44 | GND | power_in |
| 45 | GND | power_in |
| 46 | GND | power_in |
| 47 | GND | power_in |
| 48 | GND | power_in |
| 49 | GND | power_in |
| 50 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.tme.eu/ng/en/details/rn52-i_rm/iot-wifi-bluetooth-modules/microchip-technology/)



Microchip RN52 DS70005120A via TME. Tables 1-1 to 1-4 and Figures 1-1 to 1-3 pp. 2&#x2013;6. Keepout p. 13, reflow p. 15 and RN52-I/RM order p. 22.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth` |
| 4 | `class_2` |
| 5 | `audio` |
| 14 | `microchip` |
| 15 | `rn52_i_rm` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm)



[Browse this category](../../navigation/electronic/module/bluetooth/class_2/audio/microchip/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).