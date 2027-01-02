# Top-Up EC12PL RGB illuminated 24-pulse incremental encoder with push switch and knurled shaft

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/switch/rotary_encoder/24_pulse/rgb/push_button/through_hole/top_up/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4USH7R`** or the three words **ladder later vacant**.






## Drawing and model handoff

- **assembly** — Check clip fit on 1.5 mm PCB, panel clearance, LED currents, 3.3 V operation, switch polarity and debounce. Keep M1 and M2 free of signal routing.
- **board evidence** — S2 matches colour cathodes via R24/R25/R26 330 ohm, 3 to ROT-SW and R2, 5 to 3V3, A and B to C24/C25, common ground. Tabs floating. Suffix and mounting fit unconfirmed.
- **dimensions** — Body 12.4 &#x00D7; 13.2 &#x00D7; 7.8 mm. 25.3 above PCB and 3.1 below. 14 &#x00D7; 15.1 display envelope includes washer and approximate lead thickness.
- **land pattern** — LilyPad host pattern, hand check before fabrication. Top 5 on 2.0 pitch at -7, lower 3 at 2.5 pitch and +7.5, all 1.1 drills. M1/M2 at &#x00B1;5.55 use host 2.1 round plated holes. Drawing shows 2.0 &#x00D7; 2.1 rectangular openings at &#x00B1;5.6. Round holes may foul clip corners.
- **marking** — COM-15141 product photo has no readable fixed legend. Omit print, retain pin-one fabrication indicator only on footprint.
- **model reference** — EC12PSD-062 and supplier photo. Nut and washer fitted. Simplified thread rings, spring tabs, knurl count, opaque approximation to frosted clear shaft. LED off.
- **orientation** — Mounting side, pin 1 top left. 1&#x2013;5 across top, A C B along bottom, shaft central.
- **package reference** — 8RU(R) common anode. 6 mm knurled shaft, M9 &#x00D7; 0.75 bushing, 14 mm washer, 11 across flats nut.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Top-Up Industry |
| OOMP ID | `electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r` |
| Type | Switch |
| Package / style | rotary encoder |
| Outline | 14.0 &#x00D7; 15.1 mm |
| Documented pins | 10 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Encoder | 5 V DC, 0.5 to 5 mA per phase, 10 mA max common |
| Illumination | Common anode RGB. Verify LED operating current and individual forward voltages. |
| Rotation | 24 pulses and 24 detents |
| Switch | Normally open, 5 V DC 10 mA resistive max |
| Temperature | -10 to +70 C |





## Engineering drawings


[![Top-Up EC12PL RGB illuminated 24-pulse incremental encoder with push switch and knurled shaft A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Above Pcb | 25.3 mm |
| Body Depth | 13.2 mm |
| Body Height | 7.8 mm |
| Body Width | 12.4 mm |
| Height | 28.4 mm |
| Length | 14.0 mm |
| Pin Projection | 3.1 mm |
| Shaft Diameter | 6.0 mm |
| Thread Pitch | 0.75 mm |
| Width | 15.1 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `EC12PLRGBSDVBF-D-25K-24-24C-8RU(R)` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | K_RED | passive |
| 2 | K_GREEN | passive |
| 3 | SW | passive |
| 4 | K_BLUE | passive |
| 5 | ANODE/SW | passive |
| A | A | passive |
| B | B | passive |
| C | COM | passive |
| M1 | TAB1 | passive |
| M2 | TAB2 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://www.sparkfun.com/rotary-encoder-illuminated-rgb.html)



Top-Up EC12PSD-062 drawing B p. 1 and specification A pp. 1, 6, 9&#x2013;10, SparkFun COM-15141. See queue/301_600/evidence/502/spec.pdf and photo.jpg. Exclude older EC12PSD-017 61/08-6H.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `switch` |
| 3 | `rotary_encoder` |
| 4 | `24_pulse` |
| 5 | `rgb` |
| 6 | `push_button` |
| 7 | `through_hole` |
| 14 | `top_up` |
| 15 | `ec12plrgbsdvbf_d_25k_24_24c_8ru_r` |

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
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r.kicad_mod) |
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


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r)



[Browse this category](../../navigation/electronic/switch/rotary_encoder/24_pulse/rgb/push_button/through_hole/top_up/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).