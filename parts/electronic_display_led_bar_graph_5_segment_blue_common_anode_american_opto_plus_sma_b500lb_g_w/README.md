# American Opto Plus SMA-B500LB G/W 5-segment blue common-anode LED bar graph

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/led_bar_graph/5_segment/blue/common_anode/american_opto_plus/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7PFGAA`** or the three words **sheriff armed opera**.






## Drawing and model handoff

- **assembly** — Confirm grey face, pin 1 bevel and front mounting before ordering. Check LED current and LM3914 headroom at low battery voltage. Keep driver dissipation within limits in bar mode.
- **board evidence** — MyoWare LED Shield D3 and D4, both R180. Pin 6 SHLD_PWR. Pins 1&#x2013;5 to LM3914V U2 pads 1/20/19/18/17 on D3 and 16/15/14/13/12 on D4. DIO-13127 specifies the family only.
- **dimensions** — 20.20 &#x00D7; 16.90 &#x00D7; 3.10 mm, &#x00B1;0.25 unless specified. Five 2.4 &#x00D7; 11.5 mm apertures on 4.05 mm centres. R2.10 corner by pin 1.
- **land pattern** — Front mount SparkFun pattern. Lands 2.40 &#x00D7; 2.88 on 5.08 pitch, rows 17.68 apart. Page 4 reverse mount has mirrored numbering, 3 mm pads and a reflector cutout. Do not transfer that pattern.
- **marking** — Page 3 places order and date on the underside. No legend on the viewing face. Omit underside printing and variable codes.
- **model reference** — Page 3 outline and DEV-13688 photo. Unlit white windows, grey mask, white reflector and dark PCB. Layer finishes and small edge details illustrative.
- **orientation** — Look into the display. Pin 1 at lower left, 1&#x2013;3 along bottom, 4&#x2013;6 right to left along top. Segment A nearest pin 1.
- **package reference** — SMA-B500LB G/W pp. 2&#x2013;4, grey face, white bars, six castellations.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | American Opto Plus |
| OOMP ID | `electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w` |
| Type | Display |
| Package / style | led bar graph |
| Outline | 20.2 &#x00D7; 16.9 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Continuous current | 30 mA absolute maximum at 25 &#x00B0;C, derate by 0.3 mA/&#x00B0;C above 25 &#x00B0;C |
| Emission | Blue, 470 nm typical at 20 mA |
| Forward voltage | 3.2 V typical, 4 V maximum per die at 20 mA |
| Interface | Common anode pin 6. Five separate cathode sinks, three parallel dies per segment. |
| Operating temperature | &#x2212;40 to +105 &#x00B0;C |





## Engineering drawings


[![American Opto Plus SMA-B500LB G/W 5-segment blue common-anode LED bar graph A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 3.1 mm |
| Length | 20.2 mm |
| Segment Length | 11.5 mm |
| Segment Pitch | 4.05 mm |
| Segment Width | 2.4 mm |
| Terminal Pitch | 5.08 mm |
| Width | 16.9 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `SMA-B500LB G/W` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K_A | passive |
| 2 | K_B | passive |
| 3 | K_C | passive |
| 4 | K_D | passive |
| 5 | K_E | passive |
| 6 | A_COMMON | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.aopled.com/smd-bar-graph-display.html)



American Opto Plus SMA-B500LB G/W preliminary Rev A (2013-11-26) pp. 2&#x2013;5. Candidate for DIO-13127. DEV-13688 description confirms blue. SparkFun assembly photograph supports grey face and white bars. Exact suffix inferred, confirm against BOM.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `led_bar_graph` |
| 4 | `5_segment` |
| 5 | `blue` |
| 6 | `common_anode` |
| 14 | `american_opto_plus` |
| 15 | `sma_b500lb_g_w` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w)



[Browse this category](../../navigation/electronic/display/led_bar_graph/5_segment/blue/common_anode/american_opto_plus/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).