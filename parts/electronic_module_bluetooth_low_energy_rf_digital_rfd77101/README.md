# RF Digital Simblee RFD77101 Bluetooth Low Energy radio module with antenna, LGA-45

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/rf_digital/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7RK8FX`** or the three words **shove cousin topple**.






## Drawing and model handoff

- **assembly** — Keep 3, 5 and 10 isolated. Verify RF ground layout and edge placement, rise time, SWD and programming support. Confirm supply availability.
- **board evidence** — Rank 109. Both SparkFun layouts match perimeter coordinates. They use smaller 0.9 mm internal pads. Compare ISO_PAD and SI_STRIP on 1,2,4 against p. 4 GND and original RF layout before substituting. Never assume these nets are ground.
- **dimensions** — 7 &#x00D7; 10 &#x00D7; 2.2 mm, external pitch 0.5 mm, four internal 1.50 mm ground squares.
- **land pattern** — Page 11, 6.61 mm row centres, 1.00 &#x00D7; 0.25 perimeter lands. Ground pad 42 index chamfer simplified on PCB. Check central paste and antenna keepout.
- **marking** — SparkFun breakout photo https://cdn.sparkfun.com/assets/learn_tutorials/4/4/4/bob.png with pin 1 upper left. Represent only RF DIGITAL and RFD77101 in plain type. Omit certification artwork, small identifiers and variable text.
- **model reference** — RF Digital pp. 1 and 10, encapsulated module. Substrate split, central chamfer and corner radii illustrative.
- **orientation** — Top view per p. 3, pin 1 at upper left, short row along bottom. Rotate p. 10 counterclockwise.
- **package reference** — Simblee R71 module with 45 lands.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | RF Digital |
| OOMP ID | `electronic_module_bluetooth_low_energy_rf_digital_rfd77101` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 7.0 &#x00D7; 10.0 mm |
| Documented pins | 45 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Interfaces | GPIO, ADC, SPI, I&#x00B2;C, UART |
| Processor | ARM Cortex-M0 |
| Radio | Bluetooth Smart with integrated antenna |
| Supply voltage | 1.8 to 3.6 V |
| Temperature | -40 to 85 &#x00B0;C |





## Engineering drawings


[![RF Digital Simblee RFD77101 Bluetooth Low Energy radio module with antenna, LGA-45 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.2 mm |
| Length | 7.0 mm |
| Outer Pitch | 0.5 mm |
| Width | 10.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `RFD77101` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | power_in |
| 3 | DNC | no_connect |
| 4 | GND | power_in |
| 5 | DNC | no_connect |
| 6 | GND | power_in |
| 7 | VDD | power_in |
| 8 | RST/SWDIO | bidirectional |
| 9 | FACT/SWDCLK | input |
| 10 | DNC | no_connect |
| 11 | P0.19 | bidirectional |
| 12 | P0.17 | bidirectional |
| 13 | P0.18 | bidirectional |
| 14 | P0.16 | bidirectional |
| 15 | P0.15 | bidirectional |
| 16 | P0.12 | bidirectional |
| 17 | P0.11 | bidirectional |
| 18 | P0.09 | bidirectional |
| 19 | GND | power_in |
| 20 | P0.08 | bidirectional |
| 21 | P0.05 | bidirectional |
| 22 | P0.03 | bidirectional |
| 23 | P0.01 | bidirectional |
| 24 | P0.02 | bidirectional |
| 25 | P0.00 | bidirectional |
| 26 | P0.07 | bidirectional |
| 27 | P0.10 | bidirectional |
| 28 | P0.13 | bidirectional |
| 29 | P0.14 | bidirectional |
| 30 | GND | power_in |
| 31 | P0.06 | bidirectional |
| 32 | P0.04 | bidirectional |
| 33 | P0.20 | bidirectional |
| 34 | P0.23 | bidirectional |
| 35 | P0.24 | bidirectional |
| 36 | P0.21 | bidirectional |
| 37 | P0.22 | bidirectional |
| 38 | P0.25 | bidirectional |
| 39 | P0.28 | bidirectional |
| 40 | P0.29 | bidirectional |
| 41 | P0.30 | bidirectional |
| 42 | GND | power_in |
| 43 | GND | power_in |
| 44 | GND | power_in |
| 45 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/simblee-breakout-board-hookup-guide/all)



RF Digital RFD77101 v1.0. Pinout pp. 3&#x2013;4, operating conditions p. 8, dimensions and land pattern pp. 10&#x2013;11, order p. 13.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_rf_digital_rfd77101)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 14 | `rf_digital` |
| 15 | `rfd77101` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_rf_digital_rfd77101.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_rf_digital_rfd77101.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_rf_digital_rfd77101)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/rf_digital/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).