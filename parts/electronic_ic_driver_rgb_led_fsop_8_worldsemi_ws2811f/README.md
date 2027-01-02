# Worldsemi WS2811F three-channel RGB constant-current driver, 0.80 mm pitch FSOP-8

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/driver/rgb_led/fsop_8/worldsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`67EMQU`** or the three words **pair future salute**.






## Drawing and model handoff

- **assembly** — Leave 7 open. Check load drive, logic-level margin at 5 V, supply limiting and bypassing per pp. 3&#x2013;6, and timing against actual revision. Higher-voltage applications require the external network. Do not apply strip supply directly to logic VDD.
- **board evidence** — Adafruit Neo RGB STEMMA IC1 R90, WS2811 device option F. 1&#x2013;3 RGB outputs N$7&#x2013;N$9, 4 GND, 5 DOUT, 6 DIN N$10, 8 5V. Legacy SET 7 is left open, correct for F where this is NC. Distinct from catalogue WS2811 SOP-8 at 1.27 mm pitch.
- **dimensions** — 3.25 &#x00D7; 1.65 &#x00D7; 1.00 mm nominal mould over 0.05 mm standoff. Overall span 2.85. SOT23-8 heading on p. 6 specifies 0.80 pitch and 0.35 wide terminals.
- **land pattern** — Original Neo RGB STEMMA lands 0.35 &#x00D7; 1.02 on 2.00 row spacing and 0.80 pitch. Foot length nominal 0.4. Outer copper &#x00B1;1.51 vs nominal lead tips &#x00B1;1.425. Review margins with assembler. KiCad SOT-23-8 at 0.65 pitch is incompatible.
- **marking** — Worldsemi product image https://www.world-semi.com/assets/products/ws2811f-fsop8.webp with left notch. Print fixed WS2811F only. Omit second-line numeric field. Notch orientation agrees with p. 6 rotated 180 degrees.
- **model reference** — Worldsemi package p. 6 rotated 180&#x00B0;. Lead forming, mould radius and notch depth illustrative.
- **orientation** — Rotate p. 6 top view 180&#x00B0; with notch on left and pin 1 lower left. Pins 1&#x2013;4 run left to right, 5&#x2013;8 return opposite.
- **package reference** — Worldsemi WS2811F V2.5. PDF p. 2 pinout, p. 3 electrical limits, p. 4 timing, pp. 5&#x2013;6 supply examples, p. 6 package, p. 7 FSOP8 revision history. Product lists FSOP8 (23-8).


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Worldsemi |
| OOMP ID | `electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f` |
| Type | IC |
| Package / style | fsop 8 |
| Outline | 3.25 &#x00D7; 2.85 mm |
| Documented pins | 8 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Channel current | 13.5 to 18.5 mA at 5 V per channel |
| Din threshold | High &#x2265;0.7 VDD, low &#x2264;0.3 VDD |
| Interface | Single-wire RGB, MSB first. Reset low >350 &#x00B5;s. |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply voltage | 4.5 to 5.5 V electrical test range, logic VDD |





## Engineering drawings


[![Worldsemi WS2811F three-channel RGB constant-current driver, 0.80 mm pitch FSOP-8 A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 1.0 mm |
| Body Width | 1.65 mm |
| Height | 1.05 mm |
| Lead Pitch | 0.8 mm |
| Lead Thickness | 0.15 mm |
| Lead Width | 0.35 mm |
| Length | 3.25 mm |
| Width | 2.85 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `WS2811F` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | OUTR | output |
| 2 | OUTG | output |
| 3 | OUTB | output |
| 4 | GND | power_in |
| 5 | DO | output |
| 6 | DIN | input |
| 7 | NC | no_connect |
| 8 | VDD | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.world-semi.com/products/ws2811f.html)



Worldsemi WS2811F V2.5. PDF p. 2 pinout, p. 3 electrical limits, p. 4 timing, pp. 5&#x2013;6 supply examples, p. 6 package, p. 7 FSOP8 revision history. Product lists FSOP8 (23-8).





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `driver` |
| 4 | `rgb_led` |
| 5 | `fsop_8` |
| 14 | `worldsemi` |
| 15 | `ws2811f` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f)



[Browse this category](../../navigation/electronic/ic/driver/rgb_led/fsop_8/worldsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).