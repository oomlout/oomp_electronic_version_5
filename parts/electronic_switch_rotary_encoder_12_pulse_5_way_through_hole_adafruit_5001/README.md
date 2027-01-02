# Adafruit 5001 ANO rotary navigation encoder, 12 pulses, 24 detents, five buttons

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/rotary_encoder/12_pulse/5_way/through_hole/adafruit/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Files](#files)

Find this part by its short code **`501GDW`** or the three words **lens glass fancy**.






## Drawing and model handoff

- **assembly** — Keep commons separate. Verify delivered switch direction, A/B phase and continuity, ninth hole clearance and seating with the original 45 degree board orientation.
- **board evidence** — Both Adafruit ANO X1 sites have identical electrical centres. Breakout exports both commons, I2C grounds both. Six unplated drills agree despite differing EAGLE clearance diameters.
- **dimensions** — &#x00D8;34.4 flange, &#x00D8;32 outer ring, &#x00D8;22.9 wheel, &#x00D8;8.1 centre, 6 high with 3.50 pins. Default tolerance &#x00B1;0.4. Verify actuator clearance.
- **land pattern** — OOMP_Custom:electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001 retains both X1 board patterns. Nine &#x00D8;1.40 plated holes with &#x00D8;2.54 lands, four &#x00D8;4 clearances at radius 15, two &#x00D8;1.60 locators on 9 pitch. ANO drawing rounded coordinates differ up to 0.02 and labels only eight &#x00D8;1.4.
- **marking** — Four directional triangle recesses and sixteen dimples per 5001-04. No printed text on face. The dimples are independent of detent count.
- **model reference** — Glossy black controls and metal leads per 5001-00, 03 and 04. Approximate flange, grooves, backing and contact offsets. Actuator motion omitted.
- **orientation** — Guide assigns S1 centre and S2&#x2013;5 down, right, up, left. COMA serves A, B and S1, COMB the four directions. Guide clarifies the missing B connection in the diagram. Key orientation by S1 and COM_B.
- **package reference** — 5001 ANO series. Bare scroll wheel assembly. Display includes all nine electrical terminals.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Adafruit |
| OOMP ID | `electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001` |
| Type | Switch |
| Package / style | rotary encoder |
| Outline | &#x00D8;34.40 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Contact resistance initial max milliohm | 300 |
| Detents | 24 |
| Operating temperature | 0 to 40 &#x00B0;C, no icing |
| Pulses per revolution | 12 |
| Rated current ma | 1 |
| Rated voltage v dc | 10 |





## Engineering drawings


[![Adafruit 5001 ANO rotary navigation encoder, 12 pulses, 24 detents, five buttons A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Bezel Diameter | 32.0 mm |
| Body Height | 6.0 mm |
| Button Diameter | 8.1 mm |
| Height | 9.5 mm |
| Lead Length | 3.5 mm |
| Length | 34.4 mm |
| Scroll Wheel Diameter | 22.9 mm |
| Width | 34.4 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `5001` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| A | ENC_A | passive |
| B | ENC_B | passive |
| COM_A | COM_A | passive |
| COM_B | COM_B | passive |
| S1 | Centre | passive |
| S2 | Down | passive |
| S3 | Right | passive |
| S4 | Up | passive |
| S5 | Left | passive |







## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `rotary_encoder` |
| 4 | `12_pulse` |
| 5 | `5_way` |
| 6 | `through_hole` |
| 14 | `adafruit` |
| 15 | `5001` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001)



[Browse this category](../../navigation/electronic/switch/rotary_encoder/12_pulse/5_way/through_hole/adafruit/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).