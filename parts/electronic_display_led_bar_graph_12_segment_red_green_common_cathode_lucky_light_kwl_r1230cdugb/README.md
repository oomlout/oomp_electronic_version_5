# Lucky Light KWL-R1230CDUGB 12-segment common-cathode red and green LED bar graph

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/led_bar_graph/12_segment/red_green/common_cathode/lucky_light/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1E7SKF`** or the three words **casual zero canvas**.






## Drawing and model handoff

- **assembly** — Check row fit and clearance before placement. Maintain paired cathode nets, verify multiplex drive, colour order and current limit each channel.
- **board evidence** — Both boards sites use common pins 1,6,7 and leave redundant common pins 14,9,8 open. Original rotated clockwise, 7.20 rows with 0.10 stagger vs 7.42 aligned. BL-AR12Z3010 footprint name does not establish equivalence.
- **dimensions** — Use drawing 30.4 x 10.1 x 8.0, leads 6.3 &#x00B1;0.5 rather than rounded vendor listing 30 x 10 x 7. Bars 1.74 wide.
- **land pattern** — Centre 14 holes on 2.54 by 7.42, diameter 0.5 leads. Use 0.8 drill and 1.68 land based on source, confirm tolerance.
- **marking** — Side print Luckylight and KWL-R1230CDUGB per https://cdn-shop.adafruit.com/970x728/1719-04.jpg . Omit third variable line. No text on top.
- **model reference** — Drawing p. 3 with black face and white diffusers as photographed, off. Window height, chamfer and foot recess estimated.
- **orientation** — Pin 1 lower left with side legend in front and chamfer by segment A. Pin 14 opposite pin 1.
- **package reference** — 14 round leads and twelve bicolour bars A&#x2013;L. Full part named by both reference values.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Lucky Light |
| OOMP ID | `electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb` |
| Type | Display |
| Package / style | led bar graph |
| Outline | 30.4 &#x00D7; 10.1 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Absolute maximum | 25 mA at 25 C, derate 0.4 mA/C above 25 C. 100 mA peak only 1/10 duty and 0.1 ms. |
| Configuration | Common cathode pairs 1/14 A-D, 6/9 E-H, 7/8 I-L. Red 2/3/4/5, yellow-green 13/12/11/10. |
| Forward voltage | 20 mA red 1.8 V typ 2.4 max, green 2.2 V typ 2.8 max |
| Peak wavelength | Red 660 nm and yellow-green 575 nm |





## Engineering drawings


[![Lucky Light KWL-R1230CDUGB 12-segment common-cathode red and green LED bar graph A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Height | 8.0 mm |
| Height | 14.3 mm |
| Length | 30.4 mm |
| Pitch | 2.54 mm |
| Row Pitch | 7.42 mm |
| Terminal Length | 6.3 mm |
| Width | 10.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `KWL-R1230CDUGB` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K_ABCD | passive |
| 2 | R_AEI | passive |
| 3 | R_BFJ | passive |
| 4 | R_CGK | passive |
| 5 | R_DHL | passive |
| 6 | K_EFGH | passive |
| 7 | K_IJKL | passive |
| 8 | K_IJKL | passive |
| 9 | K_EFGH | passive |
| 10 | G_DHL | passive |
| 11 | G_CGK | passive |
| 12 | G_BFJ | passive |
| 13 | G_AEI | passive |
| 14 | K_ABCD | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/1719)



Lucky Light W123010A/BEG V.2 pp. 2&#x2013;4. C common cathode. Adafruit 1719 and kit 1721. Exclude A common anode.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `led_bar_graph` |
| 4 | `12_segment` |
| 5 | `red_green` |
| 6 | `common_cathode` |
| 14 | `lucky_light` |
| 15 | `kwl_r1230cdugb` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb)



[Browse this category](../../navigation/electronic/display/led_bar_graph/12_segment/red_green/common_cathode/lucky_light/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).