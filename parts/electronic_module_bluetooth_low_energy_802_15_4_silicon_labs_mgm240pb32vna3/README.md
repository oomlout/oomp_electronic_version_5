# Silicon Labs MGM240PB32VNA3 Bluetooth LE and 802.15.4 module, built-in antenna, +20 dBm

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/module/bluetooth_low_energy_802_15_4/silicon_labs/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2SS1DI`** or the three words **element wasp farm**.






## Drawing and model handoff

- **assembly** — Align antenna to PCB edge. Clear all copper, components and traces on every layer within antenna zone. Review inner layers manually. Leave RFOUT open. Reset low drive only.
- **board evidence** — Thing Plus Matter U1 IC-16860. 36 contacts agree, 15 at 3.3 V, 33 floating, PA01 and PA02 debug. Guide confirms module family and radio. Check full suffix and packing.
- **dimensions** — 12.90 x 15.00 &#x00B1;0.2 mm, height 2.15 &#x00B1;0.20 mm. 0.80 substrate, 1.35 shield height. Pads 1.6 x 0.6.
- **land pattern** — P. 49 figure 8.3 oval 2.4 x 0.6 at pitch 1.0. Side columns at &#x00B1;5.65, bottom row y=6.7. 8.8 x 4.8 antenna keepout on both outer copper layers.
- **marking** — Fig. 8.4 bottom centre part and model lines. Omit logo, QR, production and certification data.
- **model reference** — Figs. 8.1-8.2. Shield, PCB, plated contacts and index. Antenna details and finishes approximate for display.
- **orientation** — Top view antenna north, pad 1 northwest. Shield index below antenna toward left. Figure 8.2 mirrored to top.
- **package reference** — MGM240P32A with 36 underside terminals and integrated antenna. P. 4 cut tape ordering code.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Silicon Labs |
| OOMP ID | `electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3` |
| Type | Module |
| Package / style | bluetooth low energy 802 15 4 |
| Outline | 12.9 &#x00D7; 15.0 mm |
| Documented pins | 36 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Flash | 1536 kB |
| Packaging | Cut tape |
| Ram | 256 kB |
| Supply | 1.8 to 3.8 V, nominal 3.3 V for high power |
| Temperature | -40 to +105 C |
| Wireless | 2.4 GHz Bluetooth LE and IEEE 802.15.4 |





## Engineering drawings


[![Silicon Labs MGM240PB32VNA3 Bluetooth LE and 802.15.4 module, built-in antenna, +20 dBm A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.15 mm |
| Length | 12.9 mm |
| Pcb Thickness | 0.8 mm |
| Pitch | 1.0 mm |
| Shield Length | 11.8 mm |
| Shield Width | 8.4 mm |
| Width | 15.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MGM240PB32VNA3` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | PB04 | bidirectional |
| 3 | PB03 | bidirectional |
| 4 | PB02 | bidirectional |
| 5 | PB01 | bidirectional |
| 6 | PB00 | bidirectional |
| 7 | PA00 | bidirectional |
| 8 | PA01 | bidirectional |
| 9 | PA02 | bidirectional |
| 10 | PA03 | bidirectional |
| 11 | PA04 | bidirectional |
| 12 | PA05 | bidirectional |
| 13 | PA06 | bidirectional |
| 14 | GND | power_in |
| 15 | VDD | power_in |
| 16 | PA07 | bidirectional |
| 17 | PA08 | bidirectional |
| 18 | PD03 | bidirectional |
| 19 | PD02 | bidirectional |
| 20 | PD01 | bidirectional |
| 21 | PD00 | bidirectional |
| 22 | PC00 | bidirectional |
| 23 | GND | power_in |
| 24 | PC01 | bidirectional |
| 25 | PC02 | bidirectional |
| 26 | PC03 | bidirectional |
| 27 | PC04 | bidirectional |
| 28 | PC05 | bidirectional |
| 29 | PC06 | bidirectional |
| 30 | PC07 | bidirectional |
| 31 | ~{RESET} | input |
| 32 | GND | power_in |
| 33 | RFOUT | bidirectional |
| 34 | GND | power_in |
| 35 | GND | power_in |
| 36 | GND | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://learn.sparkfun.com/tutorials/sparkfun-thing-plus-matter---mgm240p-hookup-guide/hardware-overview)



Silicon Labs MGM240P Rev 1.0 pp. 4, 8, 36-37, 44, 48-50. SparkFun Hardware Overview names MGM240PB32VNA with built-in antenna and +20 dBm. See evidence/472/photo.jpg under queue/301_600.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `module` |
| 3 | `bluetooth_low_energy_802_15_4` |
| 14 | `silicon_labs` |
| 15 | `mgm240pb32vna3` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3)



[Browse this category](../../navigation/electronic/module/bluetooth_low_energy_802_15_4/silicon_labs/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).