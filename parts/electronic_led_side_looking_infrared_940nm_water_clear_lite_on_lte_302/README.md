# Lite-On LTE-302 side-looking 940 nm infrared emitter, 40&#x00B0;

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/side_looking/infrared/940nm_water_clear/lite_on/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`31Z8TM`** or the three words **exact frost giant**.






## Drawing and model handoff

- **assembly** — Review pulsed drive before use. The 20 &#x03A9; path can exceed 50 mA. Verify actual peak, carrier, duty and thermal limits separately from the specified 10 &#x00B5;s test. Check beam clearance, polarity and eye safety.
- **board evidence** — SparkFun ESP8266 IR Blaster D1 SIDE_EMITTER, DIO-10904 SEN-00241. Package cites LTE-302. C at &#x2212;1.27 to Q1 pad 3. A at +1.27 via R6 20 &#x03A9; to 3.3 V.
- **dimensions** — Body 4.40 &#x00D7; 1.50 &#x00D7; 5.72, lens projects 0.75 and axis 1.22 below top. Straight leads 0.50 square typical. Use minimum lengths 12.7 and 13.7.
- **land pattern** — Copy board hole pattern at 2.54 pitch with 0.80 drills and 1.7144 copper. Check finished hole against 0.707 nominal lead diagonal plus tolerances. Body includes lens envelope.
- **marking** — Clear moulding and no legible text in C575521 photo. Omit lettering. Shorter lead indicates cathode.
- **model reference** — P. 1 straight leads, minimum-length example. Clear lens radius inferred from projection, lead frame and die illustrative. Height includes leads.
- **orientation** — Facing lens, short left lead K and long right lead A. Device:LED maps 1 K, 2 A. Beam toward +Y KiCad or &#x2212;Y EAGLE.
- **package reference** — Lite-On LTE-302 through-hole side emitter per p. 1. Optical bin unspecified.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Lite-On |
| OOMP ID | `electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302` |
| Type | LED |
| Package / style | side looking |
| Outline | 4.4 &#x00D7; 2.25 mm |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Forward current | 50 mA continuous maximum at 25 &#x00B0;C |
| Forward voltage | 1.2 V typical, 1.6 V maximum at 20 mA |
| Peak wavelength nm | 940 |
| Power | 75 mW maximum at 25 &#x00B0;C |
| Pulse limit | 1 A peak only at 300 pulses per second and 10 &#x00B5;s per pulse per p. 2 |
| Reverse voltage | 5 V maximum |
| Temperature | &#x2212;40 to +85 &#x00B0;C |
| Viewing angle degrees | 40 |





## Engineering drawings


[![Lite-On LTE-302 side-looking 940 nm infrared emitter, 40&#x00B0; A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Body Depth | 1.5 mm |
| Body Height | 5.72 mm |
| Cathode Length Min | 12.7 mm |
| Height | 19.42 mm |
| Lead Length Difference Min | 1.0 mm |
| Lead Pitch | 2.54 mm |
| Lead Thickness | 0.5 mm |
| Lead Width | 0.5 mm |
| Length | 4.4 mm |
| Lens Axis From Top | 1.22 mm |
| Lens Projection | 0.75 mm |
| Width | 2.25 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `LTE-302` |
| JLCPCB | [`C575521`](https://jlcpcb.com/partdetail/C575521) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K | passive |
| 2 | A | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Lite-On BNS-OD-C131/A4 pp. 1&#x2013;2. Original SparkFun LTE-302 footprint links to this drawing. C575521 shows a clear side lens.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `side_looking` |
| 4 | `infrared` |
| 5 | `940nm_water_clear` |
| 14 | `lite_on` |
| 15 | `lte_302` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302)



[Browse this category](../../navigation/electronic/led/side_looking/infrared/940nm_water_clear/lite_on/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).