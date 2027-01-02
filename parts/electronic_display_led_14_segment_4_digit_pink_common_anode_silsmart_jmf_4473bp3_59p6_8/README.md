# Silsmart JMF-4473BP3-59P6.8 pink four-digit 14-segment common-anode LED display

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/led_14_segment/4_digit/pink/common_anode/silsmart/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`2M8P8Y`** or the three words **drink round bleak**.






## Drawing and model handoff

- **assembly** — Check pin 1 from the display side, row fit and lead length. Confirm current limiting and scan duty. Do not apply the breakout supply directly to segments.
- **board evidence** — Qwiic U1 MR0, -PINK. All 16 nets match digit and COM grouping. Separate VK16K33 IC1. Placed COMP-14892 differs from device default COMP-15045, so confirm stocked colour before assigning.
- **dimensions** — 40 &#x00D7; 16 &#x00D7; 8 housing including feet, 6.3 &#x00B1;0.5 protruding leads. Lead section beyond 0.51 width unspecified. Row spacing 12.15, span 17.78, insets 9.84 and 12.38.
- **land pattern** — Use p.3 nominal positions and 0.75 drills as on source board. 1.60 lands. Source row spacing is 12.24 with 1.6764 and 1.524 lands. Check lead section and drill tolerances.
- **marking** — COM-16919 unlit top has a black mask with orange segment windows and no printed text. Do not print demo characters, PCB labels or sample number.
- **model reference** — Approximate white case, support rails, round leads and bevelled segment shapes. Digit height 11.95 and 10 degree slant. Pink when driven, orange windows when unlit.
- **orientation** — Facing digits, pin 1 bottom left, 8 bottom right, 9 top right, 16 top left. Rows shifted 1.27 left of body centre. Reverse side placement mirrors this pattern.
- **package reference** — Silsmart p.3 mechanical and matrix diagrams. Through-hole 0.47 inch LED display with four digits, centre colon and decimal after digit three.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Silsmart |
| OOMP ID | `electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8` |
| Type | Display |
| Package / style | led 14 segment |
| Outline | 40.0 &#x00D7; 16.0 mm |
| Documented pins | 16 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Anodes | Digits 1&#x2013;4 select A&#x2013;G1 on pins 16,15,11,8 and G2,H,J,K,L,M,N on 1,2,10,9 respectively. Pin 7 selects punctuation. |
| Cathodes | 14 A/G2/D1/D2, 13 B/H/DP, 4 C/J, 3 D/K, 6 E/L, 12 F/M, 5 G1/N. |
| Emission | Pink, 2.7&#x2013;3.6 V at 20 mA |
| Limits | Absolute maximum 20 mA continuous, 80 mA peak, 70 mW and 6 V reverse. Derate above 25 &#x00B0;C. Pulse duty not specified. |
| Operating temperature | &#x2212;20 to +80 &#x00B0;C |
| Type | Passive multiplexed LED matrix, 9 common anodes and 7 shared cathodes. No integrated controller. |





## Engineering drawings


[![Silsmart JMF-4473BP3-59P6.8 pink four-digit 14-segment common-anode LED display A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 7.0 mm |
| Case Height | 8.0 mm |
| Digit Height | 11.95 mm |
| Digit Slant Degrees | 10.0 mm |
| Height | 14.3 mm |
| Lead Length | 6.3 mm |
| Lead Pitch | 2.54 mm |
| Lead Width | 0.51 mm |
| Length | 40.0 mm |
| Pin 1 Left Inset | 9.84 mm |
| Row Spacing | 12.15 mm |
| Width | 16.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `JMF-4473BP3-59P6.8` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DIG_1B | passive |
| 2 | DIG_2B | passive |
| 3 | K_D_K | passive |
| 4 | K_C_J | passive |
| 5 | K_G1_N | passive |
| 6 | K_E_L | passive |
| 7 | DIG_DOTS | passive |
| 8 | DIG_4A | passive |
| 9 | DIG_4B | passive |
| 10 | DIG_3B | passive |
| 11 | DIG_3A | passive |
| 12 | K_F_M | passive |
| 13 | K_B_H | passive |
| 14 | K_A_G2 | passive |
| 15 | DIG_2A | passive |
| 16 | DIG_1A | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/sparkfun-qwiic-alphanumeric-display-pink.html)



Zhongshan Silsmart Optoelectronics sample Y190704-023 dated 2019-07-29 pp.1&#x2013;3 via SparkFun GitHub. COM-16919 lists the populated breakout. This order is the display only.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `led_14_segment` |
| 4 | `4_digit` |
| 5 | `pink` |
| 6 | `common_anode` |
| 14 | `silsmart` |
| 15 | `jmf_4473bp3_59p6_8` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8)



[Browse this category](../../navigation/electronic/display/led_14_segment/4_digit/pink/common_anode/silsmart/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).