# Worldsemi WS2812 5050 RGB addressable LED with six terminals

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/5050/rgb/ws2812/worldsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`Y5BGQO`** or the three words **blue kiwi brass**.






## Drawing and model handoff

- **assembly** — Confirm the fitted six-terminal part, supply isolation and cascade direction. Current Adafruit inventory is not an exact-order guarantee.
- **board evidence** — Rank 19. All 53 six-pad layouts map DO to 1, DI to 2, VDD to 3, NC to 4, LEDVDD to 5 and VSS to 6. NC is open, VSS grounded. Verify the single N$8 controller supply. Legacy pads are 2.0 &#x00D7; 1.1 mm on 4.0 mm rows at 1.7 mm pitch, so review solder coverage. The source name WS28115050 is ambiguous.
- **dimensions** — Body 5.0 mm square, 5.4 mm terminal span. Three 1.0 mm terminals per side on 1.60 mm centres. The drawing omits height. Use the 1.85 mm KiCad estimate for display only.
- **land pattern** — KiCad 1.5 &#x00D7; 1.0 mm pads with 3.4 mm inner gap, 4.90 mm centre spacing and 1.60 mm pitch per p. 2.
- **marking** — The top outline shows the pin 1 chamfer. No printed part code shown. Omit pin numbers, RGB labels and internal drawing annotations.
- **model reference** — KiCad six-terminal 5050 STEP. Use the recessed disk as an unlit lens. White housing, neutral resin and silver terminals are illustrative. Internal wires are absent.
- **orientation** — Pin 1 at the chamfered lower right in the p. 2 top view. Rotate 180&#x00B0; to KiCad pad 1 at upper left. NC is opposite DOUT.
- **package reference** — Original six-contact WS2812 with separate LED and control supplies. Exclude four-contact WS2812B, bare WS2811 controller and SK6812 substitutes.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Worldsemi |
| OOMP ID | `electronic_led_5050_rgb_ws2812_worldsemi_ws2812` |
| Type | LED |
| Package / style | 5050 |
| Outline | 5.0 &#x00D7; 5.0 mm |
| Documented pins | 6 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Function | Integrated RGB driver and LED, control supply pin 3 and LED supply pin 5 |
| Input | VIH &#x2265;0.7 VDD and VIL &#x2264;0.3 VDD |
| Protocol | 800 kbit/s single wire, 24 bits GRB MSB first, reset low over 50 &#x00B5;s |
| Supply | 4.5&#x2013;5.5 V electrical test range on p. 3. Use 5 V nominal. Do not use the absolute maximum table as a supply recommendation. |





## Engineering drawings


[![Worldsemi WS2812 5050 RGB addressable LED with six terminals A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Span | 5.4 mm |
| Length | 5.0 mm |
| Model Height | 1.85 mm |
| Terminal Pitch | 1.6 mm |
| Width | 5.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `WS2812` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | DOUT | output |
| 2 | DIN | input |
| 3 | VCC | power_in |
| 4 | NC | no_connect |
| 5 | VDD | power_in |
| 6 | VSS | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.adafruit.com/product/1379)



Worldsemi WS2812 Intelligent control LED integrated light source. Original six-lead outline and terminal functions PDF p. 2, electrical conditions p. 3, timing and GRB order pp. 4&#x2013;5. Adafruit 1379 hosts the drawing but may supply newer four-pin alternatives.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_5050_rgb_ws2812_worldsemi_ws2812)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `5050` |
| 4 | `rgb` |
| 5 | `ws2812` |
| 14 | `worldsemi` |
| 15 | `ws2812` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_5050_rgb_ws2812_worldsemi_ws2812.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_5050_rgb_ws2812_worldsemi_ws2812.kicad_mod) |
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
| **Led ws2812 plcc6 5.0x5.0mm p1.6mm** | — | [STEP](data/kicad_models/LED_SMD.3dshapes/LED_WS2812_PLCC6_5.0x5.0mm_P1.6mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_5050_rgb_ws2812_worldsemi_ws2812)



[Browse this category](../../navigation/electronic/led/5050/rgb/ws2812/worldsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).