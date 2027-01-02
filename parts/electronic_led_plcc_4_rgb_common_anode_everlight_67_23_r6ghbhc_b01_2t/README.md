# Everlight 67-23/R6GHBHC-B01/2T PLCC-4 common-anode RGB LED

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/plcc_4/rgb/common_anode/everlight/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`T64PPM`** or the three words **below car estate**.






## Drawing and model handoff

- **assembly** — Confirm BOM and actual brightness at 3.3 V. Green and blue typical VF at 10 mA exceeds the supply. Do not assume rated intensity or addressable control.
- **board evidence** — Tsunami Qwiic D4 DIO-12986 at R180. EAGLE references this order in footprint description. Pin 1 through R55 220 &#x03A9;, 2 R53 100 &#x03A9;, 3 R54 100 &#x03A9; and 4 +3.3 V.
- **dimensions** — Span 3.50 &#x00B1;0.20, moulded top 3.20 &#x00D7; 2.70, end view 2.8 &#x00B1;0.2, height 1.90 &#x00B1;0.20. Rectangular window 2.64 &#x00D7; 2.14.
- **land pattern** — Reflow lands 1.80 &#x00D7; 0.75, horizontal gap 1.60, vertical gap 0.70, centres &#x00B1;1.70 by &#x00B1;0.725. Custom lands match board.
- **marking** — C264607 and p.1 show no printed top legend. Preserve moulded cathode corner.
- **model reference** — Use p.9 and C264607 window in place of preliminary p.2 circle. Clear resin, lead wraps, reflector and die positions illustrative. Bond wires omitted.
- **orientation** — Rotate top and land views 180&#x00B0; for KiCad. Chamfer by pin 1 red upper left, 2 green lower left, 3 blue lower right, 4 common anode upper right.
- **package reference** — Everlight DSE-0001349 rev 6 p.9, common anode, PLCC-4 white with clear window.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Everlight |
| OOMP ID | `electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t` |
| Type | LED |
| Package / style | plcc 4 |
| Outline | 3.5 &#x00D7; 2.8 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Configuration | Common anode with three individually driven cathodes, no onboard controller. |
| Forward current | 25 mA absolute maximum per die at 25 &#x00B0;C. Derate with temperature. |
| Forward voltage | At 10 mA per channel, R/G/B typically 2.0/3.5/3.5 V and maximum 2.4/3.9/3.9 V. |
| Peak wavelength nm | 632 / 518 / 468 at 10 mA |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Viewing angle degrees | 120 |





## Engineering drawings


[![Everlight 67-23/R6GHBHC-B01/2T PLCC-4 common-anode RGB LED A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.9 mm |
| Lead Pitch | 1.45 mm |
| Lead Width | 0.75 mm |
| Length | 3.5 mm |
| Maximum Width | 3.0 mm |
| Mould Length | 3.2 mm |
| Top Width | 2.7 mm |
| Width | 2.8 mm |
| Window Length | 2.64 mm |
| Window Width | 2.14 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `67-23/R6GHBHC-B01/2T` |
| JLCPCB | [`C264607`](https://jlcpcb.com/partdetail/C264607) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K_R | passive |
| 2 | K_G | passive |
| 3 | K_B | passive |
| 4 | A | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Everlight DSE-0001349 rev 6 pp. 1&#x2013;3 and 9. Exact package reference from SparkFun EAGLE. The 2005 preliminary drawing shows a different window. Verify production revision.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `plcc_4` |
| 4 | `rgb` |
| 5 | `common_anode` |
| 14 | `everlight` |
| 15 | `67_23_r6ghbhc_b01_2t` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t)



[Browse this category](../../navigation/electronic/led/plcc_4/rgb/common_anode/everlight/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).