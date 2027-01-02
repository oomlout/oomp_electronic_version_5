# EastRising ER-OLED0.91-1W white 128 &#x00D7; 32 SPI OLED, 0.91 inch, 15-way solder tail

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/oled/0_91_inch/128_x_32_pixel/white/15_pin/eastrising/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`83YFRL`** or the three words **sound silly seat**.






## Drawing and model handoff

- **assembly** — Verify tail side and pin 1 before hand soldering. Check glass placement separately. Pins 5 and 7 share the nominal 3.3 V rail at the touching limits of VBAT and VDD. Confirm tolerances and pump enable. Pin 15 is the boosted rail, distinct from board VCC.
- **board evidence** — TeensyView OLED1 LCD-13577. Actual bottom copper, holes, C2P through VCC and 32x128 value match EastRising. Ignore OLED128X64SIDE and legacy package text. WiseChip comparison has 30 ways at 0.70 and holes 16 apart. C3/C4 are pump capacitors, R1 390k to IREF.
- **dimensions** — Glass 30 &#x00D7; 11.50 &#x00D7; 1.45. Extended span 46.30. Active window 22.384 &#x00D7; 5.584 at X/Y offsets 2.10 mm from top left. Two &#x00D8;0.8 holes 9.25 apart.
- **land pattern** — Flex termination only. 15 paste-free 2.50 &#x00D7; 0.35 lands at 0.65 pitch. Two &#x00D8;0.8 NPTH 5.05 from land centres vs 4.90 from finger centres. Recheck 0.15 mm offset and alignment tolerance.
- **marking** — Show unpowered black display. Sample pixels on p. 2 are demo content. No verified fixed flex text for this revision. SparkFun board photo shows plain copper tail.
- **model reference** — Unfolded panel per p. 5. Approximate glass layers, adhesive, neck transitions, traces and finishes. Installed bend radius and folded envelope not specified.
- **orientation** — Viewing face up with flex on right, fingers underneath, 1 at bottom. Master is viewed from solder side. Mirror X onto PCB back to reproduce TeensyView. In top board coordinates the holes must be right of the lands and pin 1 below pin 15.
- **package reference** — Bare white glass and solder flex, not the TeensyView PCB. Order 1W per SparkFun listing and EastRising p. 2. No order suffix legible on the installed panel.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | EastRising |
| OOMP ID | `electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w` |
| Type | Display |
| Package / style | oled |
| Outline | 46.3 &#x00D7; 11.5 mm |
| Documented pins | 15 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Driver | SSD1306, four-wire SPI |
| Logic input high min | 0.8 &#x00D7; VDD |
| Resolution | 128 &#x00D7; 32 white, 1/32 duty |
| Supply voltage | VDD 1.65&#x2013;3.3 V, VBAT 3.3&#x2013;4.2 V, VCC 7&#x2013;7.5 V generated or external |





## Engineering drawings


[![EastRising ER-OLED0.91-1W white 128 &#x00D7; 32 SPI OLED, 0.91 inch, 15-way solder tail A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 5.584 mm |
| Active Width | 22.384 mm |
| Flex Thickness | 0.1 mm |
| Height | 1.45 mm |
| Lead Pitch | 0.65 mm |
| Length | 46.3 mm |
| Panel Length | 30 mm |
| Pixel Pitch | 0.175 mm |
| Tail Length | 16.3 mm |
| Width | 11.5 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ER-OLED0.91-1W` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | C2P | passive |
| 2 | C2N | passive |
| 3 | C1P | passive |
| 4 | C1N | passive |
| 5 | VBAT | power_in |
| 6 | VSS | power_in |
| 7 | VDD | power_in |
| 8 | ~{CS} | input |
| 9 | ~{RES} | input |
| 10 | D/~{C} | input |
| 11 | SCLK | input |
| 12 | SDIN | input |
| 13 | IREF | passive |
| 14 | VCOMH | passive |
| 15 | VCC | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-teensyview.html)



SparkFun TeensyView product 14048 specifies white, 128 &#x00D7; 32 and SSD1306 and links EastRising Rev 1.0. White ordering p. 2, panel and pinout pp. 4&#x2013;7, internal pump p. 9, voltages p. 11. WiseChip UG-2832TSWGG01 drawing rules out the legacy footprint name.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `oled` |
| 4 | `0_91_inch` |
| 5 | `128_x_32_pixel` |
| 6 | `white` |
| 7 | `15_pin` |
| 14 | `eastrising` |
| 15 | `er_oled0_91_1w` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_oled_0_91_inch_128_x_32_pixel_white_15_pin_eastrising_er_oled0_91_1w)



[Browse this category](../../navigation/electronic/display/oled/0_91_inch/128_x_32_pixel/white/15_pin/eastrising/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).