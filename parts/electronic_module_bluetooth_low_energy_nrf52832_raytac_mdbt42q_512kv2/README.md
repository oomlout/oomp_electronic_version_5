# Raytac MDBT42Q-512KV2 nRF52832 Bluetooth LE module with chip antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf52832/raytac/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`5CYAXT`** or the three words **matter unhappy ghost**.






## Drawing and model handoff

- **assembly** — Verify V2 and firmware, DC/DC parts, ground on 1/12/24/39 and antenna clearance all layers per pp.8&#x2013;12. Limit inner land paste to prevent lift.
- **board evidence** — Rank 987 Adafruit Feather 3406 U1 MDBT42 nRF52832 3.3V. Pins 2/3 SDA/SCL, 13/14 X4, 19/21 TX/RX, 22/23 NFC, 35 reset, 36/37 SWD. 40/41 open. Feather confirms memory, links V2, installed revision unconfirmed.
- **dimensions** — 16 &#x00D7; 10 &#x00D7; 2.2 +0.2/&#x2212;0.15 mm. PCB thickness estimated. Outer 0.7 pitch with gaps, two internal pads.
- **land pattern** — KiCad matches p.9, 1.4 &#x00D7; 0.4 pads except 1/39 width 0.8 and internal 1 &#x00D7; 0.4. EAGLE 1.6 &#x00D7; 0.48, 1.6 &#x00D7; 0.9, 1.2 &#x00D7; 0.5. Bottom row 0.05 offset.
- **marking** — Raytac p.17 and Adafruit 4077 show shield text with antenna left. Keep fixed maker, FCC, IC, CMIIT and model lines. Omit logos and date-dependent yellow dot.
- **model reference** — Rotate module 90&#x00B0; CCW for display. P.6 shield, ceramic chip, blue PCB and plated edge contacts. Estimate shield relief, antenna details and castellation depths. No local STEP.
- **orientation** — KiCad top view antenna up, GND 1 left, GND 39 right. V2 pp.6,13&#x2013;14 match legacy KiCad MDBT42Q-512K pin functions including 40 P0.24 and 41 P0.23.
- **package reference** — Raytac 41-pad V2 with chip antenna, not P512KV2. Tray MD-240A2-S19 or reel MD-240A2-S19R.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Raytac |
| OOMP ID | `electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 16 &#x00D7; 10 mm |
| Documented pins | 41 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Decoupling | DEC4 regulator input/output, DCC switching output |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Processor | nRF52832, 512 KB flash, 64 KB RAM |
| Radio | 2.4 GHz BLE, chip antenna |
| Supply | 1.7 to 3.6 V, rise to 1.7 V within 60 ms |





## Engineering drawings


[![Raytac MDBT42Q-512KV2 nRF52832 Bluetooth LE module with chip antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Antenna Keepout Depth | 3.8 mm |
| Height | 2.2 mm |
| Length | 16 mm |
| Pcb Thickness | 0.8 mm |
| Pitch | 0.7 mm |
| Width | 10 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MDBT42Q-512KV2` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | P0.25 | bidirectional |
| 3 | P0.26 | bidirectional |
| 4 | P0.27 | bidirectional |
| 5 | P0.28/AIN4 | bidirectional |
| 6 | P0.29/AIN5 | bidirectional |
| 7 | P0.30/AIN6 | bidirectional |
| 8 | P0.31/AIN7 | bidirectional |
| 9 | DEC4 | passive |
| 10 | DCC | power_out |
| 11 | VDD | power_in |
| 12 | GND | power_in |
| 13 | P0.00/XL1 | bidirectional |
| 14 | P0.01/XL2 | bidirectional |
| 15 | P0.02/AIN0 | bidirectional |
| 16 | P0.03/AIN1 | bidirectional |
| 17 | P0.04/AIN2 | bidirectional |
| 18 | P0.05/AIN3 | bidirectional |
| 19 | P0.06 | bidirectional |
| 20 | P0.07 | bidirectional |
| 21 | P0.08 | bidirectional |
| 22 | P0.09/NFC1 | bidirectional |
| 23 | P0.10/NFC2 | bidirectional |
| 24 | GND | power_in |
| 25 | P0.11 | bidirectional |
| 26 | P0.12 | bidirectional |
| 27 | P0.13 | bidirectional |
| 28 | P0.14/TRACEDATA3 | bidirectional |
| 29 | P0.15/TRACEDATA2 | bidirectional |
| 30 | P0.16/TRACEDATA1 | bidirectional |
| 31 | P0.17 | bidirectional |
| 32 | P0.18/TRACEDATA0 | bidirectional |
| 33 | P0.19 | bidirectional |
| 34 | P0.20/TRACECLK | bidirectional |
| 35 | P0.21/RESET | bidirectional |
| 36 | SWDCLK | input |
| 37 | SWDIO | bidirectional |
| 38 | P0.22 | bidirectional |
| 39 | GND | power_in |
| 40 | P0.24 | bidirectional |
| 41 | P0.23 | bidirectional |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.raytac.com/product/ins.php?index_id=31)



Raytac Ver.P 2025-07-14 pp.6&#x2013;14,17,20&#x2013;21. Adafruit 4077 photograph. DigiKey 13677592 via Raytac. Order direct MD-240A2-S19 tray or S19R reel.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 4 | `nrf52832` |
| 14 | `raytac` |
| 15 | `mdbt42q_512kv2` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf52832/raytac/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).