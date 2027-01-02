# Northern Mechatronics NM180100LTR LoRa and Bluetooth Low Energy module, LGA-81

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/lora/bluetooth_low_energy/northern_mechatronics/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2K6TDV`** or the three words **double army equip**.






## Drawing and model handoff

- **assembly** — Power analog and digital together, BT concurrently or later, LoRa typically last. Check radio network and SX1262 mode before reuse. Do not feed voltage to H1 or J2. Confirm stencil yield.
- **board evidence** — SparkFun expLoRaBLE 17506 U3 IC-15464. All 81 positions and pin identities match after alias normalization. A3 LoRa and A5 BLE separate nets. C2 SWDCK, G5 SWDIO, C1 active low reset. H2/H4/H6/H8 3.3 V. H1/J2 and TX indicators open.
- **dimensions** — 12.8 &#x00B1;0.2 square, 2.4 &#x00B1;0.1 high. 9 &#x00D7; 9 at 1.35 pitch, 10.8 &#x00B1;0.1 span, 0.70 square lands.
- **land pattern** — Fig. 4 square 0.70 copper and paste with 0.75 mask opening. SparkFun square copper and mask match but uses &#x00D8;0.60 paste. Confirm mask registration and stencil.
- **marking** — NM180100 per fig. 3 and SparkFun 17506-02. Read left to right from A1 above left. Omit logo, ICAO field, date and revision.
- **model reference** — Fig. 3 and SparkFun 17506-01. Gold lands, laminate and rolled shield with four holes. Internal components omitted. Shield thickness, radii, holes and finish illustrative.
- **orientation** — Top view larger index hole at upper left A1 LORA_TX, A9 GPIO18 upper right, J1/J9 GND lower corners. Skip row I. 26 grounds.
- **package reference** — NM180100LTR, shielded 81-land module. Table 13, figures 1 and 3&#x2013;5. Exclude ES/E samples.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Northern Mechatronics |
| OOMP ID | `electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr` |
| Type | Module |
| Package / style | lora |
| Outline | 12.8 &#x00D7; 12.8 mm |
| Documented pins | 81 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Ambient temperature | &#x2212;40 to +85 &#x00B0;C |
| External crystal | 32.768 kHz |
| Radios | SX1262 LoRa and Apollo3 Blue BLE |
| Supply voltage | 1.8 to 3.6 V each, 3.3 V typical |





## Engineering drawings


[![Northern Mechatronics NM180100LTR LoRa and Bluetooth Low Energy module, LGA-81 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Grid Span | 10.8 mm |
| Height | 2.4 mm |
| Length | 12.8 mm |
| Pad Width | 0.7 mm |
| Pitch | 1.35 mm |
| Width | 12.8 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `NM180100LTR` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A1 | LORA_TX | output |
| A2 | GND | power_in |
| A3 | LORA_ANT | passive |
| A4 | GND | power_in |
| A5 | BT_ANT | passive |
| A6 | GND | power_in |
| A7 | BT_TX | output |
| A8 | GPIO41 | bidirectional |
| A9 | GPIO18 | bidirectional |
| B1 | GND | power_in |
| B2 | GND | power_in |
| B3 | GND | power_in |
| B4 | GND | power_in |
| B5 | GND | power_in |
| B6 | GND | power_in |
| B7 | GND | power_in |
| B8 | GPIO17 | bidirectional |
| B9 | GPIO11 | bidirectional |
| C1 | ~{RESET} | input |
| C2 | GPIO20 | bidirectional |
| C3 | GPIO14 | bidirectional |
| C4 | GPIO0 | bidirectional |
| C5 | GPIO1 | bidirectional |
| C6 | GPIO2 | bidirectional |
| C7 | GPIO45 | bidirectional |
| C8 | GPIO16 | bidirectional |
| C9 | GPIO29 | bidirectional |
| D1 | GND | power_in |
| D2 | GPIO30 | bidirectional |
| D3 | GPIO23 | bidirectional |
| D4 | GND | power_in |
| D5 | GND | power_in |
| D6 | GND | power_in |
| D7 | GPIO3 | bidirectional |
| D8 | GPIO19 | bidirectional |
| D9 | GND | power_in |
| E1 | GPIO10 | bidirectional |
| E2 | GPIO9 | bidirectional |
| E3 | GPIO24 | bidirectional |
| E4 | GND | power_in |
| E5 | GND | power_in |
| E6 | GND | power_in |
| E7 | GPIO31 | bidirectional |
| E8 | GPIO34 | bidirectional |
| E9 | XI | input |
| F1 | GPIO8 | bidirectional |
| F2 | GPIO37 | bidirectional |
| F3 | GPIO26 | bidirectional |
| F4 | GND | power_in |
| F5 | GND | power_in |
| F6 | GND | power_in |
| F7 | GPIO35 | bidirectional |
| F8 | GPIO33 | bidirectional |
| F9 | XO | output |
| G1 | GPIO6 | bidirectional |
| G2 | GPIO49 | bidirectional |
| G3 | GPIO25 | bidirectional |
| G4 | GPIO46 | bidirectional |
| G5 | GPIO21 | bidirectional |
| G6 | GPIO32 | bidirectional |
| G7 | GPIO15 | bidirectional |
| G8 | GPIO13 | bidirectional |
| G9 | GPIO12 | bidirectional |
| H1 | LORA_DCSW | power_out |
| H2 | V_LORA | power_in |
| H3 | GND | power_in |
| H4 | V_BT | power_in |
| H5 | GND | power_in |
| H6 | V_DIG | power_in |
| H7 | GND | power_in |
| H8 | V_ANA | power_in |
| H9 | GPIO28 | bidirectional |
| J1 | GND | power_in |
| J2 | LORA_VREG | power_out |
| J3 | GPIO48 | bidirectional |
| J4 | GPIO7 | bidirectional |
| J5 | GPIO5 | bidirectional |
| J6 | GPIO4 | bidirectional |
| J7 | GPIO22 | bidirectional |
| J8 | GPIO27 | bidirectional |
| J9 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://northernmechatronics.com/product/nm180100/)



Northern Mechatronics NM180100 rev. A.5 pp. 7&#x2013;9, 16, 19&#x2013;20, 23. LTR is the tape and reel module, not the EVB or Feather board. SparkFun U3 carrier unspecified.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `lora` |
| 4 | `bluetooth_low_energy` |
| 14 | `northern_mechatronics` |
| 15 | `nm180100ltr` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr)



[Browse this category](../../navigation/electronic/module/lora/bluetooth_low_energy/northern_mechatronics/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).