# Worldsemi WS2812B-4020-G1 side-emitting addressable RGB LED

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/4020_side_view/rgb/ws2812b/worldsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`9HN2IB`** or the three words **veteran scare quantum**.






## Drawing and model handoff

- **assembly** — Exclude BLM Badge at 3.3 V below 3.7 V minimum. Verify V+ range and input thresholds on Hallowing and MagTag, LED current, GRB timing, land offsets and side-light clearance before selection. No board assignments.
- **board evidence** — All 14 Adafruit WS2812B_4020 sites use the same original lands 0.50 &#x00D7; 1.25 at X &#x00B1;1.30 and &#x00B1;0.45, Y +0.75 KiCad. Same chain pinout. MagTag four MR180 mirrored. Hallowing M4 four on V+ and BLM Badge six on 3.3 V. Suffix unspecified.
- **dimensions** — 3.98 +0.05/0 across, 1.70 &#x00B1;0.03 in emission direction, 2.00 +0.05/0 high when mounted. Front opening 3.02 &#x00D7; 1.37.
- **land pattern** — Page 2 four 0.42 &#x00D7; 1.30 mm lands at 0.85 mm centres starting at body midline. Drawing has no mask or stencil adjustments.
- **marking** — White package with C0.35 corner feature per p. 1. No verified text on either C42417614 photo. Silk dot indicates DIN on the board.
- **model reference** — Page 1 and C42417614 photo and reference. White reflector with recessed unlit aperture, rear dimple and wrapped contacts. Taper, encapsulant and internal detail illustrative.
- **orientation** — Page 2 component view, light exits towards negative KiCad Y. Rear row reads 4 VSS, 3 DOUT, 2 VDD, 1 DIN left to right. Front corner cue on VSS end.
- **package reference** — Side-view RGB, integrated driver. Worldsemi G1 order only. The existing OPSCO SK6812SIDE-A entry shares signal names but has no reviewed land pattern. Do not alias.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Worldsemi |
| OOMP ID | `electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1` |
| Type | LED |
| Package / style | 4020 side view |
| Outline | 3.98 &#x00D7; 1.7 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Data | 800 kbit/s, GRB, MSB first, reset low at least 280 &#x00B5;s |
| Input high min | 0.65 &#x00D7; VDD |
| Operating temperature | &#x2212;40 to +65 &#x00B0;C |
| Output current | 36 mA typical total at full white and 5 V |
| Supply limits v | 3.7 to 5.3 |
| Timing | T0H 220&#x2013;380 ns. T1H, T0L and T1L 580&#x2013;1000 ns. Bit period at least 1.25 &#x00B5;s. |





## Engineering drawings


[![Worldsemi WS2812B-4020-G1 side-emitting addressable RGB LED A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 2.0 mm |
| Length | 3.98 mm |
| Pitch | 0.85 mm |
| Width | 1.7 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `WS2812B-4020-G1` |
| JLCPCB | [`C42417614`](https://jlcpcb.com/partdetail/C42417614) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DIN | input |
| 2 | VDD | power_in |
| 3 | DOUT | output |
| 4 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Worldsemi WS2812B-4020-G1 via C42417614. Chinese sheet pp. 1&#x2013;2 outline, mounting, pads and ratings, pp. 3&#x2013;4 timing, GRB and cascade. Product views saved in queue/601_1100/evidence/622/.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `4020_side_view` |
| 4 | `rgb` |
| 5 | `ws2812b` |
| 14 | `worldsemi` |
| 15 | `ws2812b_4020_g1` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1)



[Browse this category](../../navigation/electronic/led/4020_side_view/rgb/ws2812b/worldsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).