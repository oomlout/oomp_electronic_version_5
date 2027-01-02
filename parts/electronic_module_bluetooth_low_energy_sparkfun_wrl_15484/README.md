# SparkFun WRL-15484 Artemis V1 Apollo3 Bluetooth Low Energy module

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/sparkfun/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3BS3ZA`** or the three words **fetch corn suggest**.






## Drawing and model handoff

- **assembly** — Connect both VDD pins and all six grounds. Keep ground pours out of the antenna area on the right. Prefer antenna overhang at board edge when practical. Check manually per p. 10. No enforced RF keepout.
- **board evidence** — Rank 25. All 11 placements match pad centres and size pairs after a 0.50 mm origin shift and mirroring two bottom placements. Historical alphanumeric pad names map to the same signals. Verify local paste, RF environment and revision before reuse.
- **dimensions** — 15.50 &#x00D7; 10.50 &#x00D7; 2.30 mm. Guide p. 4. Footprint centred on PCB.
- **land pattern** — 57 lands 0.40 &#x00D7; 0.60 mm, rotated along the left edge. Square 0.60 mm lands 22 and 38. Equal paste openings and 0.10 mm mask expansion per side. Review mask slivers with fabricator.
- **marking** — Four shield lines transcribed from SparkFun gallery image 3. Model ArtemisV1. Centred layout illustrative. Omit logos, compliance symbols and antenna ink. Source https://www.sparkfun.com/media/catalog/product/1/5/15484-SparkFun_Artemis_Module_-_Low_Power_Machine_Learning_BLE_Cortex-M4F-02.jpg?optimize=low&bg-color=255,255,255&fit=bounds&height=700&width=700&canvas=700:700
- **model reference** — Integration Guide pp. 4&#x2013;5 and manufacturer photograph. Red PCB, metallic shield, 59 gold pads, blue chip antenna. Shield radii, stack heights, individual antenna dimensions and passive simplified. No internal electronics.
- **orientation** — Top view antenna to right, pin 1 GND upper right of land array at (4, &#x2212;4.5). Pads 22 and 38 at upper and lower left.
- **package reference** — 59-pad LGA module. Use module numbers, not processor GPIO numbers.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | SparkFun |
| OOMP ID | `electronic_module_bluetooth_low_energy_sparkfun_wrl_15484` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 15.5 &#x00D7; 10.5 mm |
| Documented pins | 59 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Current | 6 &#x00B5;A/MHz from flash at 3.3 V, 1 &#x00B5;A deep sleep with RTC and BLE off at 3.3 V |
| Processor | Ambiq Apollo3 Cortex-M4F, 48 MHz nominal, 96 MHz burst |
| Programming | SWD clock pad 2, SWDIO 10. Serial RX 3 and TX 9, BOOT 7 high during reset. |
| Radio | Bluetooth 5 LE with onboard 2.4&#x2013;2.5 GHz chip antenna |
| Supply | 1.75&#x2013;3.63 V |





## Engineering drawings


[![SparkFun WRL-15484 Artemis V1 Apollo3 Bluetooth Low Energy module A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.3 mm |
| Length | 15.5 mm |
| Outer Pitch | 1.0 mm |
| Row Spacing | 0.8 mm |
| Width | 10.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `WRL-15484` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | passive |
| 2 | GPIO20 | passive |
| 3 | GPIO49 | passive |
| 4 | GPIO39 | passive |
| 5 | GPIO40 | passive |
| 6 | GPIO9 | passive |
| 7 | BOOT | passive |
| 8 | GPIO10 | passive |
| 9 | GPIO48 | passive |
| 10 | GPIO21 | passive |
| 11 | GPIO8 | passive |
| 12 | GPIO5 | passive |
| 13 | GPIO7 | passive |
| 14 | GPIO35 | passive |
| 15 | GPIO4 | passive |
| 16 | GPIO24 | passive |
| 17 | GPIO22 | passive |
| 18 | GPIO23 | passive |
| 19 | GPIO27 | passive |
| 20 | GPIO14 | passive |
| 21 | GPIO28 | passive |
| 22 | GND | passive |
| 23 | GPIO6 | passive |
| 24 | GPIO32 | passive |
| 25 | GPIO25 | passive |
| 26 | GPIO12 | passive |
| 27 | GPIO26 | passive |
| 28 | GPIO13 | passive |
| 29 | GPIO15 | passive |
| 30 | GPIO33 | passive |
| 31 | GPIO34 | passive |
| 32 | GPIO11 | passive |
| 33 | GPIO29 | passive |
| 34 | XO | passive |
| 35 | XI | passive |
| 36 | VDD | passive |
| 37 | VDD | passive |
| 38 | GND | passive |
| 39 | GND | passive |
| 40 | GPIO19 | passive |
| 41 | GPIO18 | passive |
| 42 | GPIO16 | passive |
| 43 | GPIO17 | passive |
| 44 | GPIO31 | passive |
| 45 | GPIO41 | passive |
| 46 | GPIO45 | passive |
| 47 | GND | passive |
| 48 | GPIO2 | passive |
| 49 | GPIO1 | passive |
| 50 | nRESET | passive |
| 51 | GPIO0 | passive |
| 52 | GPIO43 | passive |
| 53 | GPIO42 | passive |
| 54 | GPIO3 | passive |
| 55 | GPIO36 | passive |
| 56 | GPIO38 | passive |
| 57 | GPIO37 | passive |
| 58 | GPIO44 | passive |
| 59 | GND | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-artemis-module-low-power-machine-learning-ble-cortex-m4f.html?srsltid=AY6E960ued-MLOdQH4Wl776xuKwuYROaCo8NO632tRRCbjG_7xqiPIIU)



SparkFun WRL-15484 Artemis Integration Guide 1p0p3. Supply and processor p. 3, envelope p. 4, recommended pads and mask pp. 5&#x2013;6, assignment pp. 7&#x2013;8, keepout p. 10. Top photo 3 on product listing identifies ArtemisV1.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_sparkfun_wrl_15484)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 14 | `sparkfun` |
| 15 | `wrl_15484` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_sparkfun_wrl_15484.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_sparkfun_wrl_15484.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_sparkfun_wrl_15484)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/sparkfun/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).