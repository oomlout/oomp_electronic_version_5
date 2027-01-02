# Harvatek B3DQ3BRG-05C0001L3U1930 side-emitting addressable RGB LED, 3.2 &#x00D7; 1.5 mm

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/3215_side_view/rgb/b3dq3brg/harvatek/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`8ACU5B`** or the three words **stamp desk envelope**.






## Drawing and model handoff

- **assembly** — Hold D6 assignment. 3.3V_SW falls below the 4.5 V minimum. Confirm exact fitted variant, rail, DI and DO levels, orientation and optical clearance before assembly.
- **board evidence** — SparkFun DataLogger IoT D6 R270 DIO-18471. Pad 1 GND, 2 switched 3.3 V, 3 via RGB jumper to ESP26/RGBLED, 4 to TP1. Board gives series only.
- **dimensions** — 3.20 &#x00D7; 1.50 &#x00D7; 1.00 mm &#x00B1;0.10. Substrate 0.48 ref. Resin span 2.00, projection 1.02 inferred.
- **land pattern** — Harvatek p. 7 and board agree. VSS/VDD 0.55 &#x00D7; 0.60 at X &#x2212;0.325 Y &#x00B1;0.45. DI/DO 0.90 &#x00D7; 0.60 at X 0 Y &#x2213;1.40. Body centre X +0.51 from substrate centre.
- **marking** — Use the small pin 4 circle in the package and tape drawings. No verified lettering. DigiKey illustration filename refers to a different device and is unsuitable as marking evidence.
- **model reference** — Clear curved lens with illustrative die sizes, contact wraps and finish per drawing. Display only. X = 1.50 and Y = 3.20.
- **orientation** — KiCad top, beam +X. 1 VSS lower left, 2 VDD upper left, 3 DI top, 4 DO bottom. Lens face has mark at pin 4 per pp. 7 and 11, distinct from PCB pin 1 dot.
- **package reference** — Harvatek outline and solder pattern p. 7. Side emitting when mounted per solder drawing. Clear epoxy per p. 4.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Harvatek |
| OOMP ID | `electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930` |
| Type | LED |
| Package / style | 3215 side view |
| Outline | 1.5 &#x00D7; 3.2 mm |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Data | 800 kHz, 24-bit GRB MSB first. Allow &#x2265;250 &#x00B5;s reset low per timing figure, longer than 200 &#x00B5;s in prose. |
| Dominant wavelength nm | R 620, G 521, B 466 |
| Input | VIH &#x2265;2.7 V, VIL &#x2264;1.0 V |
| Sink current | 5 mA typical per channel |
| Supply | 4.5&#x2013;5.5 V |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Viewing angle degrees | 120 |





## Engineering drawings


[![Harvatek B3DQ3BRG-05C0001L3U1930 side-emitting addressable RGB LED, 3.2 &#x00D7; 1.5 mm A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Height | 1.0 mm |
| Length | 1.5 mm |
| Lens Projection | 1.02 mm |
| Lens Span | 2.0 mm |
| Substrate Thickness | 0.48 mm |
| Width | 3.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `B3DQ3BRG-05C0001L3U1930` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VSS | power_in |
| 2 | VDD | power_in |
| 3 | DI | input |
| 4 | DO | output |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.digikey.com/en/products/detail/harvatek-corporation/B3DQ3BRG-05C0001L3U1930/15930517)



Harvatek preliminary 29 Dec 2021 pp. 4, 7&#x2013;9 and 11. DigiKey links the PDF and explicitly lists B3DQ3BRG-05C000113U1930 as an alias. See queue/601_1100/evidence/892/guides.json. Board rail is outside specification.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `3215_side_view` |
| 4 | `rgb` |
| 5 | `b3dq3brg` |
| 14 | `harvatek` |
| 15 | `b3dq3brg_05c0001l3u1930` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930)



[Browse this category](../../navigation/electronic/led/3215_side_view/rgb/b3dq3brg/harvatek/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).