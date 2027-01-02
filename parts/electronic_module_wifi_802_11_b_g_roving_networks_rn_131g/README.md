# Roving Networks RN-131G WiFly 2.4 GHz industrial WLAN module with chip antenna and U.FL

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/wifi/802_11_b_g/roving_networks/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5OWAYI`** or the three words **mushroom violin rival**.






## Drawing and model handoff

- **assembly** — Hold assembly. Isolate 14&#x2013;16, verify pin 35 NC, boost wiring, ADC voltage, land pattern, stencil and Fig. 5 keepouts. Ground 36&#x2013;44. Keep metal clear under antenna and overhang as pp. 8&#x2013;9. Limit reflow to 220 &#x00B0;C, no water wash. Confirm radio approvals and firmware.
- **board evidence** — SparkFun WiFly GSX U1 RN-131G. P$1&#x2013;44 order, battery, regulator, UART and GND agree. MOSI/CLK/MISO on P$14&#x2013;16 conflict with Table 5 NC. Board lands 1 &#x00D7; 2 with 20 mm across side rows and 28 mm across ends. Manufacturer side separation is 19 mm. Review overlap at every pad.
- **dimensions** — 20 &#x00D7; 37 &#x00D7; 3.5 mm module. U.FL centre 2.5 from top and right edges. 44 underside terminals. Fig. 5 has 19 &#x00D7; 28 mm between opposite rows. Pitch 2 mm.
- **land pattern** — Figure 5 rotated clockwise, 1.2 mm square copper, 2 mm pitch. Corner separations from pin 1 to 44 are 1.5 by 2.5 mm, 13 to 14 are 1.5 by 1.5 mm. Centre at body centre, lower row 0.5 from edge inferred. Extend embedded partial antenna keepout to 22.6 &#x00D7; 10.5 mm through all layers. Add two &#x00D8;2 no-routing and no-exposed-copper areas per Fig. 5 Note 2. Review before PCB layout.
- **marking** — Photo p. 1 shows an RN-131C label. Omit all text, certification symbols and trace codes for the G version.
- **model reference** — Figure 4 shield and U.FL geometry. Illustrative substrate and contact relief, shield profile, antenna shape and unprinted paper label guided by the RN-131C photo p. 1.
- **orientation** — Top view, antenna at top, U.FL at upper right. Pin 1 upper left below the row of 9 antenna grounds. Count down left then counterclockwise per Fig. 3.
- **package reference** — Roving Networks RN-131-DS v3.2r. Photo and specifications pp. 1&#x2013;3, pin table pp. 5&#x2013;6, module and pads p. 7, antenna and reflow pp. 8&#x2013;11, order p. 16.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Roving Networks |
| OOMP ID | `electronic_module_wifi_802_11_b_g_roving_networks_rn_131g` |
| Type | Module |
| Package / style | wifi |
| Outline | 20.0 &#x00D7; 37.0 mm |
| Documented pins | 44 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 40 mA RX, 210 mA TX per p. 1 |
| Interface | 2.4 GHz IEEE 802.11 b/g, UART, GPIO, analogue inputs limited to 1.2 V |
| Operating temperature | &#x2212;30 to +85 &#x00B0;C |
| Supply voltage | VDD-IN 3.3 to 3.7 V with boost disabled. Disconnect VDD-IN with boost enabled. Use battery arrangement per pp. 4&#x2013;5. |





## Engineering drawings


[![Roving Networks RN-131G WiFly 2.4 GHz industrial WLAN module with chip antenna and U.FL A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna End Depth | 8.5 mm |
| Height | 3.5 mm |
| Land Size | 1.2 mm |
| Lead Pitch | 2.0 mm |
| Length | 20.0 mm |
| Width | 37.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RN-131G` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | SENSOR6 | input |
| 2 | SENSOR4 | input |
| 3 | SENSOR5 | input |
| 4 | SENSOR7 | input |
| 5 | ~{RESET} | input |
| 6 | EPC_ANT_A | passive |
| 7 | EPC_ANT_B | passive |
| 8 | SUPERCAP | passive |
| 9 | FORCE_AWAKE | input |
| 10 | GPIO13/RTS | bidirectional |
| 11 | GPIO12/CTS | bidirectional |
| 12 | UART_RX | input |
| 13 | UART_TX | output |
| 14 | NC | no_connect |
| 15 | NC | no_connect |
| 16 | NC | no_connect |
| 17 | REG_OUT | output |
| 18 | REG_IN | input |
| 19 | GND | power_in |
| 20 | VDD_BATT | power_in |
| 21 | VDD_IN | power_in |
| 22 | DMA_TX | output |
| 23 | DMA_RX | input |
| 24 | GPIO9 | bidirectional |
| 25 | GPIO8 | bidirectional |
| 26 | GPIO7 | bidirectional |
| 27 | GPIO6 | bidirectional |
| 28 | GPIO5 | bidirectional |
| 29 | GPIO4 | bidirectional |
| 30 | SENSOR1 | input |
| 31 | SENSOR2 | input |
| 32 | SENSOR3 | input |
| 33 | SENSE_PWR | power_out |
| 34 | SENSOR0 | input |
| 35 | NC | no_connect |
| 36 | GND | power_in |
| 37 | GND | power_in |
| 38 | GND | power_in |
| 39 | GND | power_in |
| 40 | GND | power_in |
| 41 | GND | power_in |
| 42 | GND | power_in |
| 43 | GND | power_in |
| 44 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.microchip.com/en-us/product/RN131)



Roving Networks RN-131-DS v3.2r. Photo and specifications pp. 1&#x2013;3, pin table pp. 5&#x2013;6, module and pads p. 7, antenna and reflow pp. 8&#x2013;11, order p. 16.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_wifi_802_11_b_g_roving_networks_rn_131g)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `wifi` |
| 4 | `802_11_b_g` |
| 14 | `roving_networks` |
| 15 | `rn_131g` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_wifi_802_11_b_g_roving_networks_rn_131g.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_wifi_802_11_b_g_roving_networks_rn_131g.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_wifi_802_11_b_g_roving_networks_rn_131g)



[Browse this category](../../navigation/electronic/module/wifi/802_11_b_g/roving_networks/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).