# Raytac MDBT40-256RV3 nRF51822 Bluetooth LE module with chip antenna

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf51822/raytac/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`89WB8T`** or the three words **staff pact advice**.






## Drawing and model handoff

- **assembly** — Extend full 10 x 4.8 mm antenna no-ground region as widely as possible on every layer at PCB edge. Also clear 2 x 1.1 mm top ground area directly south of antenna at x +0.65 per p. 8. Check P0.30 strap, regulator and low frequency clock wiring before fitting.
- **board evidence** — Nine placements, two explicitly 32 KB, antenna and revision unspecified. Different 1.85 x 0.45 mm pads, 0.225 mm farther out, extra 0.90 mm hole at (2.2,-4.45) absent from recommended lands. Pin 16 P0.30 strapped low, do not drive high.
- **dimensions** — 10 x 18 x 3.0 mm, -0.30/+0.25 mm per p. 6. Allow for product listing 3.2 mm. Shield top 2.5 mm.
- **land pattern** — A17 p. 9 top view. 42 lands 1.4 x 0.4 on 0.70 pitch. Side centres &#x00B1;4.6, south row y +8.6. Gap after 2. Outer copper keepout covers 10 x 4.798 mm, ending 0.002 mm shy of contacts.
- **marking** — A17 pp. 16-17 show the Raytac legend and single yellow dot on RV3 from date code 101 in 2021. Omit certification graphics, associated final approval line and variable codes.
- **model reference** — P. 6 dimensions and pin positions, p. 16 photograph. Approximate plating, via, shield, antenna details, colour and lettering placement.
- **orientation** — Antenna north, pin 1 upper left. Shield legend runs north to south, yellow dot at SE.
- **package reference** — MDBT40 chip antenna, RV3 32 KB. Exclude -P (PCB antenna) and 256V3 (16 KB).


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Raytac |
| OOMP ID | `electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3` |
| Type | Module |
| Package / style | bluetooth low energy |
| Outline | 10.0 &#x00D7; 18.0 mm |
| Documented pins | 42 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Antenna | Chip |
| Memory | 256 KB flash, 32 KB RAM |
| Supply | 1.8 to 3.6 V |
| Wireless | 2.4 GHz Bluetooth LE |





## Engineering drawings


[![Raytac MDBT40-256RV3 nRF51822 Bluetooth LE module with chip antenna A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.0 mm |
| Length | 10.0 mm |
| Pitch | 0.7 mm |
| Width | 18.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MDBT40-256RV3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | GND | power_in |
| 3 | AVDD | power_in |
| 4 | P0.21 | bidirectional |
| 5 | P0.22 | bidirectional |
| 6 | P0.23 | bidirectional |
| 7 | P0.24 | bidirectional |
| 8 | P0.25 | bidirectional |
| 9 | P0.26/AIN0/XL2 | bidirectional |
| 10 | P0.27/AIN1/XL1 | bidirectional |
| 11 | P0.28 | bidirectional |
| 12 | P0.29 | bidirectional |
| 13 | GND | power_in |
| 14 | VDD | power_in |
| 15 | DCC | passive |
| 16 | P0.30 | bidirectional |
| 17 | P0.00/AREF0 | bidirectional |
| 18 | P0.01/AIN2 | bidirectional |
| 19 | P0.02/AIN3 | bidirectional |
| 20 | P0.03/AIN4 | bidirectional |
| 21 | P0.04/AIN5 | bidirectional |
| 22 | P0.05/AIN6 | bidirectional |
| 23 | P0.06/AIN7/AREF1 | bidirectional |
| 24 | P0.07 | bidirectional |
| 25 | GND | power_in |
| 26 | P0.08 | bidirectional |
| 27 | P0.09 | bidirectional |
| 28 | P0.10 | bidirectional |
| 29 | P0.11 | bidirectional |
| 30 | P0.12 | bidirectional |
| 31 | P0.13 | bidirectional |
| 32 | P0.14 | bidirectional |
| 33 | P0.15 | bidirectional |
| 34 | P0.16 | bidirectional |
| 35 | SWDIO/RESET | bidirectional |
| 36 | SWCLK | input |
| 37 | P0.17 | bidirectional |
| 38 | P0.18 | bidirectional |
| 39 | P0.19 | bidirectional |
| 40 | P0.20 | bidirectional |
| 41 | DEC2 | passive |
| 42 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.raytac.com/product/ins.php?index_id=74)



Raytac MDBT40 / MDBT40-P specification A17 pp. 5&#x2013;6, 8&#x2013;14, 16&#x2013;17 and 19. Tray MD-240A1-S26, reel MD-240A1-S26R. Product page saved at queue/301_600/evidence/317/product.jpg.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy` |
| 4 | `nrf51822` |
| 14 | `raytac` |
| 15 | `mdbt40_256rv3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy/nrf51822/raytac/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).